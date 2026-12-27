from fastapi import FastAPI, UploadFile, File
from fastapi.middleware.cors import CORSMiddleware
import pandas as pd
import io

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def home():
    return {"message": "SalesScope API is running"}

@app.post("/upload")
async def upload_csv(file: UploadFile = File(...)):
    contents = await file.read()
    df = pd.read_csv(io.BytesIO(contents))

    total_revenue = 0
    if "Revenue" in df.columns:
        total_revenue = float(df["Revenue"].sum())

    preview = df.head(10).fillna("").to_dict(orient="records")

    monthly = {}
    if "Date" in df.columns and "Revenue" in df.columns:
        df["Date"] = pd.to_datetime(df["Date"], errors="coerce")
        m = df.groupby(df["Date"].dt.to_period("M").astype(str))["Revenue"].sum()
        monthly = {str(k): float(v) for k, v in m.items()}

    top_products = {}
    if "Product" in df.columns and "Revenue" in df.columns:
        t = df.groupby("Product")["Revenue"].sum().sort_values(ascending=False).head(5)
        top_products = {str(k): float(v) for k, v in t.items()}

    return {
        "filename": file.filename,
        "rows": len(df),
        "columns": list(df.columns),
        "total_revenue": total_revenue,
        "preview": preview,
        "monthly": monthly,
        "top_products": top_products
    }
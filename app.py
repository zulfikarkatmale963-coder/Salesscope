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

    return {
        "filename": file.filename,
        "rows": len(df),
        "columns": list(df.columns),
        "total_revenue": total_revenue
    }
# Week 2 Day 3: Rejected Reasons Added
from fastapi import FastAPI, UploadFile, File
from fastapi.middleware.cors import CORSMiddleware
import pandas as pd
import io

app = FastAPI()
LAST_CLEAN_DF = None

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def home():
    return {"message": "SalesScope API Online"}

@app.post("/upload")
async def upload(file: UploadFile = File(...)):
    content = await file.read()
    try:
        df_original = pd.read_csv(io.BytesIO(content))
    except Exception as e:
        return {"error": f"CSV read nahi hua: {str(e)}"}

    total_rows = len(df_original)
    df = df_original.copy()

    # 1. Duplicates pehchano
    dup_mask = df.duplicated(keep='first')
    duplicates_removed = int(dup_mask.sum())

    rejected_list = []

    # Duplicate wali rows ko rejected me daalo with Reason
    for idx, row in df[dup_mask].iterrows():
        r = row.to_dict()
        r['Reason'] = 'Duplicate Row'
        rejected_list.append(r)

    df = df[~dup_mask]

    # 2. Baaki rows check karo - Reason ke saath
    clean_rows_list = []
    for idx, row in df.iterrows():
        reason = None
        product = str(row.get('Product', '')).strip() if pd.notna(row.get('Product')) else ''
        qty = row.get('Quantity')
        price = row.get('Price')

        if product == '' or product.lower() == 'nan':
            reason = 'Missing Product'
        else:
            try:
                q = float(qty)
                if pd.isna(qty):
                    reason = 'Missing Quantity'
            except:
                reason = 'Invalid Quantity - abc / text hai'
            if not reason:
                try:
                    p = float(price)
                    if pd.isna(price):
                        reason = 'Missing Price'
                except:
                    reason = 'Invalid Price'

        if reason:
            r = row.to_dict()
            # NaN ko khaali dikhao
            for k in r:
                if pd.isna(r[k]):
                    r[k] = ''
            r['Reason'] = reason
            rejected_list.append(r)
        else:
            clean_rows_list.append(row)

    clean_df = pd.DataFrame(clean_rows_list)
    if len(clean_df) > 0:
        clean_df['Quantity'] = pd.to_numeric(clean_df['Quantity'])
        clean_df['Price'] = pd.to_numeric(clean_df['Price'])
        clean_df['Revenue'] = clean_df['Quantity'] * clean_df['Price']

    clean_rows = len(clean_df)
    rejected_rows = len(rejected_list)
    total_revenue = float(clean_df['Revenue'].sum()) if clean_rows > 0 else 0
        # Day 4-5: KPI Calculations
    if clean_rows > 0:
        total_orders = int(clean_rows)
        avg_order_value = float(clean_df['Revenue'].mean())
        avg_quantity = float(clean_df['Quantity'].mean())
        best_product = str(clean_df.groupby('Product')['Revenue'].sum().idxmax())
        best_region = str(clean_df.groupby('Region')['Revenue'].sum().idxmax())
        total_quantity = int(clean_df['Quantity'].sum())
    else:
        total_orders = 0
        avg_order_value = 0
        avg_quantity = 0
        best_product = '-'
        best_region = '-'
        total_quantity = 0
    top_products = {}
    monthly = {}
    preview = []
    columns = []
    if clean_rows > 0:
        top_products = clean_df.groupby('Product')['Revenue'].sum().sort_values(ascending=False).head(5).to_dict()
        top_products = {k: float(v) for k, v in top_products.items()}
        clean_df['Date'] = pd.to_datetime(clean_df['Date'], errors='coerce')
        clean_df['Month'] = clean_df['Date'].dt.strftime('%Y-%m')
        monthly = clean_df.groupby('Month')['Revenue'].sum().to_dict()
        monthly = {k: float(v) for k, v in monthly.items()}
        preview = clean_df.head(10).fillna('').to_dict(orient='records')
        columns = list(clean_df.columns)
        # NaN ko khaali karo - warna JSON error aayega
        for r in rejected_list:
            for k in list(r.keys()):
                if pd.isna(r[k]):
                    r[k] = ''
        global LAST_CLEAN_DF
    LAST_CLEAN_DF = clean_df.copy()
    return {
        "filename": file.filename,
        "total_rows": total_rows,
        "clean_rows": clean_rows,
        "rejected_rows": rejected_rows,
        "duplicates_removed": duplicates_removed,
        "total_revenue": total_revenue,
                "kpis": {
            "total_orders": total_orders,
            "avg_order_value": avg_order_value,
            "avg_quantity": avg_quantity,
            "best_product": best_product,
            "best_region": best_region,
            "total_quantity": total_quantity
        },
        "top_products": top_products,
        "monthly": monthly,
        "preview": preview,
        "columns": columns,
        "rejected_preview": rejected_list[:10]
    }
# Week 3 Day 1-2: Charts API
@app.get("/charts")
def charts(product: str = "All", region: str = "All"):
    if LAST_CLEAN_DF is None or LAST_CLEAN_DF.empty:
        return {"by_product": [], "by_region": [], "monthly": [], "qty_by_product": [], "products": [], "regions": []}
    d = LAST_CLEAN_DF.copy()
    if product != "All":
        d = d[d["Product"] == product]
    if region != "All":
        d = d[d["Region"] == region]
    by_product = d.groupby("Product")["Revenue"].sum().reset_index().to_dict("records")
    by_region = d.groupby("Region")["Revenue"].sum().reset_index().to_dict("records")
    qty_by_product = d.groupby("Product")["Quantity"].sum().reset_index().to_dict("records")
    d["Month"] = pd.to_datetime(d["Date"]).dt.to_period("M").astype(str)
    monthly = d.groupby("Month")["Revenue"].sum().reset_index().to_dict("records")
    products = sorted(LAST_CLEAN_DF["Product"].unique().tolist())
    regions = sorted(LAST_CLEAN_DF["Region"].unique().tolist())
    return {"by_product": by_product, "by_region": by_region, "monthly": monthly, "qty_by_product": qty_by_product, "products": products, "regions": regions}    
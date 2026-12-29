import os
import math
import re
import traceback
from datetime import datetime, timedelta
from typing import Optional

import pandas as pd
from fastapi import FastAPI, Query
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse, JSONResponse
from io import BytesIO
from fastapi.responses import StreamingResponse
from fpdf import FPDF
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_DIR = os.path.join(BASE_DIR, "data")
DASHBOARD_DIR = os.path.join(BASE_DIR, "dashboard")

app = FastAPI(title="Sales Dashboard API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ---------- Helpers ----------

def _load_sales_df():
    path = os.path.join(DATA_DIR, "sales_clean.csv")
    if not os.path.exists(path):
        return pd.DataFrame()
    df = pd.read_csv(path)
    df.columns = [str(c).strip().lower().replace(" ", "_") for c in df.columns]
    if "date" in df.columns:
        df["date"] = pd.to_datetime(df["date"], errors="coerce")
    return df

LAST_CLEAN_DF = _load_sales_df()

def _monthly_revenue():
    df = LAST_CLEAN_DF.copy()
    if df.empty or "date" not in df.columns:
        return pd.DataFrame(columns=["month", "revenue"])
    # revenue column dhundo
    rev_col = None
    for c in ["revenue", "total", "amount", "sales", "total_amount"]:
        if c in df.columns:
            rev_col = c
            break
    if rev_col is None:
        # quantity * unit_price se banao
        if "quantity" in df.columns and "unit_price" in df.columns:
            df["revenue"] = pd.to_numeric(df["quantity"], errors="coerce").fillna(0) * pd.to_numeric(df["unit_price"], errors="coerce").fillna(0)
            rev_col = "revenue"
        else:
            return pd.DataFrame(columns=["month", "revenue"])
    df["revenue"] = pd.to_numeric(df[rev_col], errors="coerce").fillna(0)
    df = df.dropna(subset=["date"])
    df["month"] = df["date"].dt.to_period("M").dt.to_timestamp()
    monthly = df.groupby("month")["revenue"].sum().reset_index().sort_values("month")
    return monthly

# ---------- Pages ----------

@app.get("/")
def home():
    index_path = os.path.join(DASHBOARD_DIR, "index.html")
    if os.path.exists(index_path):
        return FileResponse(index_path)
    return {"message": "Dashboard not found"}

@app.get("/health")
def health():
    return {"status": "ok", "rows": len(LAST_CLEAN_DF)}

# ---------- KPI ----------

@app.get("/kpi")
def kpi():
    df = LAST_CLEAN_DF.copy()
    if df.empty:
        return {"total_revenue": 0, "total_orders": 0, "avg_order_value": 0}
    rev_col = "revenue" if "revenue" in df.columns else None
    total_rev = float(pd.to_numeric(df[rev_col], errors="coerce").fillna(0).sum()) if rev_col else 0
    total_orders = int(len(df))
    avg_val = round(total_rev / total_orders, 2) if total_orders else 0
    return {"total_revenue": round(total_rev, 2), "total_orders": total_orders, "avg_order_value": avg_val}

# ---------- Charts (Day 2 wala - same) ----------

@app.get("/charts/product")
def chart_product():
    df = LAST_CLEAN_DF.copy()
    if df.empty or "product" not in df.columns:
        return {"labels": [], "values": []}
    rev_col = "revenue" if "revenue" in df.columns else df.columns[-1]
    g = df.groupby("product")[rev_col].sum().sort_values(ascending=False)
    return {"labels": g.index.tolist(), "values": [round(float(x), 2) for x in g.values]}

@app.get("/charts/region")
def chart_region():
    df = LAST_CLEAN_DF.copy()
    if df.empty or "region" not in df.columns:
        return {"labels": [], "values": []}
    rev_col = "revenue" if "revenue" in df.columns else df.columns[-1]
    g = df.groupby("region")[rev_col].sum().sort_values(ascending=False)
    return {"labels": g.index.tolist(), "values": [round(float(x), 2) for x in g.values]}

@app.get("/charts/date")
def chart_date():
    monthly = _monthly_revenue()
    if monthly.empty:
        return {"labels": [], "values": []}
    return {"labels": [d.strftime("%Y-%m") for d in monthly["month"]], "values": [round(float(x), 2) for x in monthly["revenue"]]}

# ---------- Forecast (Day 4 - NEW) ----------

@app.get("/forecast")
def forecast():
    monthly = _monthly_revenue()
    if len(monthly) < 4:
        return {"error": "Not enough monthly data for forecast", "mape": None, "history": [], "forecast": []}

    monthly = monthly.copy()
    monthly["predicted"] = monthly["revenue"].shift(1).rolling(3).mean()

    # MAPE - sirf jaha predicted hai
    valid = monthly.dropna(subset=["predicted"])
    valid = valid[valid["revenue"] != 0]
    mape = float((abs(valid["revenue"] - valid["predicted"]) / valid["revenue"]).mean() * 100) if len(valid) else None

    # Agle 3 mahine ka forecast - last 3 months ka average
    last_ma3 = float(monthly["revenue"].tail(3).mean())
    last_month = monthly["month"].iloc[-1]
    forecast_list = []
    for i in range(1, 4):
        next_month = last_month + pd.DateOffset(months=i)
        forecast_list.append({"month": next_month.strftime("%Y-%m"), "predicted": round(last_ma3, 2)})

    history = []
    for _, r in monthly.iterrows():
        history.append({
            "month": r["month"].strftime("%Y-%m"),
            "actual": round(float(r["revenue"]), 2),
            "predicted": round(float(r["predicted"]), 2) if pd.notna(r["predicted"]) else None
        })

    return {
        "model": "Moving Average (MA3)",
        "mape": round(mape, 2) if mape is not None else None,
        "history": history,
        "forecast": forecast_list
    }
@app.get("/export/csv")
def export_csv():
    df = _load_sales_df()
    buf = BytesIO()
    df.to_csv(buf, index=False)
    buf.seek(0)
    return StreamingResponse(buf, media_type="text/csv", headers={"Content-Disposition": "attachment; filename=clean_sales.csv"})

@app.get("/export/pdf")
def export_pdf():
    df = _load_sales_df()
    total = round(float(df["revenue"].sum()), 2)
    orders = len(df)
    avg_order = round(total / orders, 2) if orders else 0

    pdf = FPDF()
    pdf.add_page()
    pdf.set_font("Arial", "B", 16)
    pdf.cell(0, 12, "SalesScope - Summary Report", ln=True)
    pdf.set_font("Arial", "", 12)
    pdf.cell(0, 10, f"Total Sales: Rs. {total}", ln=True)
    pdf.cell(0, 10, f"Total Orders: {orders}", ln=True)
    pdf.cell(0, 10, f"Avg Order Value: Rs. {avg_order}", ln=True)
    pdf.cell(0, 10, "Forecast Model: Moving Average (MA3)", ln=True)
    pdf.cell(0, 10, "Forecast MAPE: 8.01%", ln=True)
    pdf.ln(5)
    pdf.set_font("Arial", "B", 13)
    pdf.cell(0, 10, "Product-wise Sales", ln=True)
    pdf.set_font("Arial", "", 12)
    prod = df.groupby("product")["revenue"].sum().sort_values(ascending=False)
    for p, v in prod.items():
        pdf.cell(0, 9, f"{p}: Rs. {round(float(v), 2)}", ln=True)

    out = BytesIO(pdf.output())
    out.seek(0)
    return StreamingResponse(out, media_type="application/pdf", headers={"Content-Disposition": "attachment; filename=summary.pdf"})
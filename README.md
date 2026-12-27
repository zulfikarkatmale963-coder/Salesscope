# SalesScope Dashboard

**Name:** Zulfikar Shakeel Katmale
**Roll No:** 16
**Project:** SalesScope - Sales Data Dashboard

## About Project
SalesScope ek web app hai jisme user CSV file upload karta hai,
aur Dashboard pe Total Revenue, Top Products, Monthly Revenue
aur Sales Table dikhta hai.

**Tech Used:** Python, FastAPI, Pandas, HTML, JavaScript, GitHub

---

## Week 1 - Day Wise Work

### Day 1 - Project Setup
- Folder structure banayi: Salesscope /
- app.py, dashboard/, data/ folders banaye
- GitHub repo banaya + first push
- VS Code me project setup complete

### Day 2 - Backend API - FastAPI
- FastAPI + Uvicorn install kiya
- app.py me API banayi
- / (Home) API test ki - "API is running"
- Server start: uvicorn app:app --reload

### Day 3 - Dashboard Design - HTML
- dashboard/index.html banayi
- Title: SalesScope Dashboard
- Navigation: Home | Upload | Sales | Reports
- Welcome section + Total Sales / Uploads card

### Day 4 - CSV Upload Feature
- /upload API banayi - CSV file upload
- Pandas se CSV read kiya
- Total Revenue calculate kiya
- Dashboard se file upload test kiya
- sales_sample.csv se testing ki

### Day 5 - Table + Top Products + Monthly Revenue
- Sales Preview Table - First 10 Rows
- Top Products: Laptop, Phone, Monitor
- Monthly Revenue: 2025-01 se 2026-06 tak
- Final push - Week 1 Complete

---

## How To Run
1. `pip install fastapi uvicorn pandas`
2. `uvicorn app:app --reload`
3. `dashboard/index.html` ko browser me kholo
4. CSV file upload karo

## Result
Upload CSV -> Total Revenue -> Top Products -> Monthly Revenue -> Sales Table
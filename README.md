# SalesScope - Sales Analytics Dashboard

A Sales Analytics Dashboard built on cleaned sales data.
It provides live charts, sales forecast and CSV/PDF export.

## Key Results
- Total Revenue: Rs. 5,76,65,500
- Total Orders: 1875
- Average Order Value: Rs. 30,754.93
- Forecast MAPE: 8.01%

## 5 Business Insights

### 1. North Region Leads in Sales
North Region recorded the highest sales of Rs. 1,52,25,500.
South Region recorded the lowest sales of Rs. 1,38,28,000.
Action: Increase marketing and offers in the South Region to close the gap.

### 2. Laptop is the Top Selling Product
Laptop generated Rs. 2,79,45,000 in sales, which is around 48% of total revenue.
Phone is second with Rs. 1,16,00,000 in sales.
Action: Focus first on Laptop stock availability and promotions.

### 3. Sales are Stable with One Peak
Monthly sales remained stable at around Rs. 30 Lakh per month.
Highest sales were in Jan 2026 at Rs. 42,90,700 and lowest in Feb 2025 at Rs. 25,04,200.
Action: Plan festive offers to repeat a peak like Jan 2026.

### 4. It is a High-Value Business
Total revenue of Rs. 5,76,65,500 came from 1875 orders.
Average Order Value is Rs. 30,754.93, which means customers place large orders.
Action: Introduce loyalty offers to bring customers back for repeat orders.

### 5. Next 3 Months are Expected to Stay Stable
Forecast Model: Moving Average (MA3), MAPE: 8.01%
Forecast for Jul, Aug and Sep 2026 is Rs. 32,99,533 per month.
Total expected sales for next 3 months: Rs. 98,98,600.
Action: Plan stock and budget in advance based on this forecast.

## Tech Stack
Python, FastAPI, Pandas, Chart.js, HTML/CSS

## How to Run
uvicorn app:app --reload
Then open: http://127.0.0.1:8000/

## Live Demo
Coming Soon - Deploying on Render

## Project Structure
- `app.py` - Main Dashboard App
- `dashboard/` - Frontend
- `data/` - Cleaned Sales Data
- `ml/` - Forecasting Model
- `notebooks/` - Analysis Notebooks
- `INSIGHTS.md` - 5 Business Insights
- `MODEL_CARD.md` - Model Details
# Model Card - SalesScope Sales Forecasting

## Model Details
- Model Name: SalesScope Forecasting Model
- Version: 1.0
- Type: Time Series Forecasting / Regression
- Developed for: SalesScope Dashboard Project

## Intended Use
- To predict future sales based on past sales data
- To help business owners plan stock and marketing
- For educational / demo purpose only

## Training Data
- Source: Historical Sales Data (CSV)
- Total Orders: 1875
- Total Revenue: ₹5.7 Cr
- Features Used: Date, Product, Quantity, Price, Category

## How It Works
1. Past sales data is cleaned and grouped by date
2. Monthly / weekly sales trend is calculated
3. Model learns the pattern and predicts future sales
4. Prediction is shown on dashboard as a chart

## Performance
- Model is evaluated on historical data trend
- Prediction is approximate, not 100% accurate
- Accuracy improves with more data

## Limitations
- Cannot predict sudden market changes
- Festival / unexpected events can affect actual sales
- Works best when data is regular and clean

## Ethical Considerations
- No personal customer data is used
- Only sales numbers are used for prediction
- Predictions should be used as guidance, not final decision

## Author
- Project: SalesScope
- Week 4 - Day 4
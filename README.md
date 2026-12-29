# SalesScope - Sales Analytics Dashboard

Sales data ko clean karke, analyse karke Dashboard banaya hai.
Live Charts, Forecast aur CSV/PDF Export ke saath.

## Key Results
- Total Revenue: Rs. 5,76,65,500
- Total Orders: 1875
- Avg Order Value: Rs. 30,754.93
- Forecast MAPE: 8.01%

## 5 Business Insights

### 1. North Region Sabse Aage Hai
North Region ne Rs. 1,52,25,500 ki sale ki - sabse zyada.
South Region sabse peeche hai Rs. 1,38,28,000 ke saath.
Action: South me marketing aur offers badhane chahiye.

### 2. Laptop Hi King Hai
Laptop se Rs. 2,79,45,000 ki sale hui - total revenue ka lagbhag 48%.
Dusre number pe Phone hai Rs. 1,16,00,000 ke saath.
Action: Laptop ka stock aur promotion pehle focus karo.

### 3. Sale Stable Hai, Ek Spike Aaya
Har mahina sale lagbhag Rs. 30 Lakh ke aas-paas rahi.
Sabse zyada Jan 2026 me Rs. 42,90,700, sabse kam Feb 2025 me Rs. 25,04,200.
Action: Jan jaisa peak dobara lane ke liye festive offer plan karo.

### 4. High-Value Business Hai
Total 1875 orders se Rs. 5,76,65,500 revenue aaya.
Avg Order Value Rs. 30,754.93 hai, matlab customer bada order karta hai.
Action: Ek customer ko repeat order ke liye loyalty offer do.

### 5. Agle 3 Mahine Bhi Stable Rahenge
Forecast Model: Moving Average (MA3), MAPE: 8.01%
Jul, Aug, Sep 2026 - Har mahina Rs. 32,99,533 ka forecast hai.
Total agle 3 mahine: Rs. 98,98,600 expected hai.
Action: Is hisaab se stock aur budget pehle se plan kar lo.

## Tech Stack
Python, FastAPI, Pandas, Chart.js, HTML/CSS

## How to Run
uvicorn app:app --reload
Fir kholo: http://127.0.0.1:8000/
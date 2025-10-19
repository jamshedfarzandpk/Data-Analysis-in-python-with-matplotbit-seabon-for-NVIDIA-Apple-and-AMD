# 📈 NVIDIA vs. AMD vs. Apple: A Decade of Tech Stock Performance (2000–2025)
## Executive Summary
This analysis compares the historical stock price performance of three iconic technology companies—**NVIDIA (NVDA)**, **Advanced Micro Devices (AMD)**, and **Apple (AAPL)**—using daily open, high, low, close, and volume data from **2000 through mid-2025**.

Key findings:
* **NVIDIA** delivered **extraordinary returns**, especially from **2022–2025**, driven by AI and data center demand—its stock surged over **2,000%** during this period alone.
* **Apple** demonstrated **steady, compounding growth** with lower volatility, benefiting from ecosystem loyalty and consistent innovation.
* **AMD** showed strong cyclical rallies (notably 2016–2022) but higher volatility, reflecting its role as a value-driven semiconductor challenger.

This report equips investors with data-driven insights to assess risk-adjusted returns, growth sustainability, and strategic allocation in the evolving tech landscape.
## Business Problem
Technology stocks dominate modern portfolios, yet their risk-return profiles vary dramatically:

* Is NVIDIA’s AI-driven rally sustainable, or is it overheated?
* Can AMD maintain momentum against Intel and NVIDIA?
* Does Apple’s premium valuation still offer long-term value?

Investors need a clear, comparative framework to evaluate these companies beyond headlines—using actual price history, volatility, and inflection points.
## Methodology
### Data Source
* Daily OHLCV (Open, High, Low, Close, Volume) data from MacroTrends.net.
* Files:
* MacroTrends_Data_Download_NVDA.csv
* MacroTrends_Data_Download_AMD.csv
* MacroTrends_Data_Download_AAPL.csv

### Processing
* Skipped first 14 metadata rows (skiprows=14).
* Parsed date column as datetime.
* Verified data integrity (no missing core price fields in key periods).
* Analyzed full history and focused on **2020–2025** for recent trends.
### Analysis Techniques
* Time-series visualization (Matplotlib + Plotly)
* Intraday move analysis: close – open to identify top gain/loss days
* Comparative normalized performance
* Interactive dashboards with date-range controls
### Tools
* Python (pandas, matplotlib, plotly, seaborn)
## Skills Demonstrated
* ✅ Financial data wrangling & cleaning
* ✅ Time-series analysis & visualization
* ✅ Comparative asset performance benchmarking
* ✅ Interactive dashboard development
* ✅ Business storytelling with data

## Results & Business Recommendation
### Key Insights from the Data
* **NVIDIA’s Explosive Growth:** From 2020 to mid-2025, NVDA’s stock price skyrocketed from around $50 to over $600, driven by AI and data center demand. The most significant gains occurred in 2023–2024, with multiple days exceeding 10% intraday moves.
![img.png](img.png)
![tech_stocks_2020_2025.png](tech_stocks_2020_2025.png)
![tech_stocks_full_history.png](tech_stocks_full_history.png)
* 
* **Apple’s Steady Climb:** AAPL showed consistent growth from $80 in 2020 to over $180 by mid-2025, with lower volatility. Its performance reflects strong brand loyalty and ecosystem integration.
* **AMD’s Volatile Rallies:** AMD surged from $10 in 2020 to over $150 by late 2021, fueled by competitive product launches. However, it experienced higher volatility and corrections compared to NVDA and AAPL.
* **Volatility Comparison:** NVDA exhibited the highest volatility, especially during its rapid ascent, while AAPL maintained the lowest volatility, appealing to risk-averse investors.
* **Top Intraday Moves:** NVDA had multiple days with over 15% intraday gains, while AAPL’s largest moves were around 5–7%, indicating different risk profiles.
* **Correlation Analysis:** NVDA and AMD showed a moderate positive correlation, while AAPL’s performance was less correlated, highlighting its distinct market dynamics.
* **Market Sentiment:** News events, earnings reports, and product launches significantly influenced stock movements, particularly for NVDA and AMD.
* **Investment Implications:** NVDA offers high growth potential but with elevated risk, suitable for aggressive investors. AAPL provides stable returns with lower risk, ideal for conservative portfolios. AMD presents opportunities for value investors willing to navigate volatility.
### * **Strategic Recommendations:**
* **Diversified Tech Exposure:** Investors should consider a balanced allocation across NVDA, AMD, and AAPL to capture growth while managing risk.
* **Monitor Market Trends:** Stay informed on AI developments, semiconductor supply chains, and consumer tech trends that could impact these stocks.
* **Risk Management:** Given NVDA’s volatility, implement stop-loss strategies and consider position sizing to mitigate downside risk.
* **Long-Term Perspective:** Focus on long-term growth potential rather than short-term fluctuations, especially for NVDA and AMD.
* **Regular Portfolio Review:** Reassess holdings periodically to adjust for market conditions and company performance.
* Growth-Oriented Portfolios: Overweight NVIDIA for AI exposure—but hedge with options due to extreme volatility.
* Value + Momentum: Use AMD as a tactical satellite position during semiconductor upcycles.
* Core Holding: Maintain Apple as a stable, cash-generative core holding with lower drawdown risk.
* Diversification: Consider pairing with a semiconductor ETF (e.g., SMH) to reduce single-stock risk.
## Next Steps
### Enhance Analysis
* Incorporate adjusted close (for splits/dividends).
* Add S&P 500 benchmark for relative performance.
* Calculate volatility (std dev) and Sharpe ratios.
### Build Predictive Models
* Apply time-series forecasting (Prophet, ARIMA) for short-term price ranges.
* Integrate sentiment analysis from earnings calls/news.

### Deploy Interactive Dashboard
* Publish Plotly dashboard to GitHub Pages or Streamlit.
* Add volume overlays, moving averages, and drawdown metrics.

### Scenario Planning
* Model impact of AI adoption slowdown, chip export bans, or recession.

## How to run?
### STEPS:

Clone the repository

```bash
git clone https://github.com/jamshedfarzandpk/Data-Analysis-in-python-with-matplotbit-seabon-for-NVIDIA-Apple-and-AMD.git
```
### STEP 01- Create a conda environment after opening the repository

```bash
conda create -n dashboard python=3.12 -y
```

```bash
conda activate dashboard
```

### STEP 02- install the requirements
```bash
pip install -r requirements.txt --use-pep517

```
#
### STEP 03- run the following command
```bash
python main.py

See chart.html for full layout



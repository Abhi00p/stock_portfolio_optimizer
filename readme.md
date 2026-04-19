# 📊 Optimized Investment Portfolio Dashboard

An interactive **Streamlit-based portfolio optimization dashboard** that helps investors analyze stock portfolios, optimize allocations using the **Sharpe Ratio**, compare cumulative returns, and discover additional stocks that may improve portfolio performance.

---

## 🚀 Features

### ✅ Portfolio Analysis
- Input custom stock tickers manually
- Select from popular predefined stocks
- Choose custom start and end dates
- Download historical stock data using **Yahoo Finance**

### ✅ Portfolio Optimization
- Uses **Modern Portfolio Theory**
- Maximizes **Sharpe Ratio**
- Optimized stock allocation weights
- Fully invested portfolio (weights sum to 100%)

### ✅ Visual Dashboard
- Pie chart for optimized portfolio allocation
- Line chart of cumulative returns
- Compare individual stocks vs optimized portfolio

### ✅ Performance Metrics
- Annual Return
- Annual Volatility
- Sharpe Ratio

### ✅ Smart Stock Suggestions
Suggests additional stocks that could improve portfolio Sharpe Ratio.

---

# 🛠️ Tech Stack

- **Python**
- **Streamlit**
- **Pandas**
- **NumPy**
- **Plotly**
- **SciPy**
- **yFinance**

---

# 📂 Project Structure

```bash
portfolio_dashboard.py
README.md
requirements.txt
2️⃣ Install Dependencies
pip install -r requirements.txt

If requirements.txt is not created yet:

pip install streamlit yfinance pandas numpy plotly scipy
▶️ Run Application
streamlit run portfolio_dashboard.py
📈 How It Works
Step 1: Select Stocks

Choose stocks manually or from the sidebar list.

Example:

AAPL, MSFT, GOOGL
Step 2: Select Date Range

Example:

Start Date: 2020-01-01
End Date: Today
Step 3: Click Analyze

The dashboard will generate:

Optimized portfolio weights
Allocation chart
Cumulative return graph
Risk-return metrics
Suggested better-performing stocks
📊 Optimization Logic

The app uses SciPy Minimize (SLSQP) to maximize portfolio Sharpe Ratio:

Main Components:
📌 Allocation Table

Shows optimized weights for each stock.

🥧 Pie Chart

Visual portfolio distribution.

📈 Cumulative Returns

Compare selected stocks with optimized portfolio.

📊 Metrics

Performance statistics.

💡 Suggestions

Extra stocks that may improve Sharpe Ratio.

📌 Example Tickers Supported
Ticker	Company
AAPL	Apple
MSFT	Microsoft
GOOGL	Google
AMZN	Amazon
TSLA	Tesla
NVDA	NVIDIA
META	Meta
JPM	JPMorgan

And many more...

⚠️ Notes
Data source: Yahoo Finance
Internet connection required
Some tickers may be excluded if historical data is incomplete
🔮 Future Improvements
Efficient Frontier Visualization
Monte Carlo Portfolio Simulation
Sector Diversification Analysis
Export Portfolio Report PDF
Live Market Prices
Cryptocurrency Support
🤝 Contributing

Contributions are welcome.

Fork repository
Create feature branch
Commit changes
Push branch
Open Pull Request
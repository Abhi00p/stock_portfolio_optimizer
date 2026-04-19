
# portfolio_dashboard.py

import streamlit as st
import yfinance as yf
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go
from datetime import date
from scipy.optimize import minimize

# === Page Config ===
st.set_page_config(layout="wide")
st.title("📊 Optimized Investment Portfolio Dashboard")

# === Ticker to Company Mapping ===
popular_ticker_names = {
    "AAPL": "Apple Inc.",
    "MSFT": "Microsoft Corp.",
    "GOOGL": "Alphabet Inc. (Google)",
    "AMZN": "Amazon.com Inc.",
    "TSLA": "Tesla Inc.",
    "META": "Meta Platforms Inc.",
    "NVDA": "NVIDIA Corp.",
    "JPM": "JPMorgan Chase & Co.",
    "BRK-B": "Berkshire Hathaway Inc.",
    "V": "Visa Inc.",
    "UNH": "UnitedHealth Group",
    "PG": "Procter & Gamble",
    "JNJ": "Johnson & Johnson",
    "HD": "Home Depot",
    "MA": "Mastercard Inc.",
    "XOM": "Exxon Mobil Corp.",
    "PEP": "PepsiCo Inc.",
    "KO": "Coca-Cola Co.",
    "BAC": "Bank of America",
    "DIS": "Walt Disney Co."
}

# === Show reference table ===
st.write("### 📘 Ticker to Company Reference")
ref_df = pd.DataFrame.from_dict(popular_ticker_names, orient="index", columns=["Company Name"]).sort_index()
ref_df.index.name = "Ticker"
st.dataframe(ref_df, use_container_width=True)

# === Sidebar Inputs ===
popular_tickers = list(popular_ticker_names.keys())

st.sidebar.write("### 🗂️ Popular Tickers")
st.sidebar.write(", ".join(popular_tickers))

manual_tickers = st.sidebar.text_input("Enter tickers (comma-separated)", "AAPL, MSFT, GOOGL")
if manual_tickers:
    tickers_list = [t.strip().upper() for t in manual_tickers.split(",") if t.strip()]
else:
    tickers_list = st.sidebar.multiselect("Or select tickers", options=popular_tickers, default=["AAPL", "MSFT", "GOOGL"])

start_date = st.sidebar.date_input("Start date", date(2020, 1, 1))
end_date = st.sidebar.date_input("End date", date.today())

# === Main Analysis ===
if st.sidebar.button("Analyze"):
    if not tickers_list:
        st.error("⚠️ Please enter or select at least one valid ticker.")
        st.stop()

    raw_data = yf.download(tickers_list, start=start_date, end=end_date, auto_adjust=False)
    if 'Adj Close' in raw_data:
        data = raw_data['Adj Close'].dropna(axis=1, how='all')
    else:
        st.error("⚠️ No 'Adj Close' data found for selected tickers.")
        st.stop()

    data = data.fillna(method="ffill").dropna(axis=1, how='any')
    original_tickers = set(tickers_list)
    used_tickers = set(data.columns)
    excluded = original_tickers - used_tickers
    if excluded:
        st.warning(f"⚠️ The following tickers were excluded due to missing data: {', '.join(excluded)}")

    if data.empty:
        st.error("⚠️ No valid price data could be extracted. Check tickers and date range.")
        st.stop()

    returns = data.pct_change().dropna()

    # === Portfolio Optimization ===
    def neg_sharpe(weights, returns):
        portfolio_return = np.sum(returns.mean() * weights) * 252
        portfolio_vol = np.sqrt(np.dot(weights.T, np.dot(returns.cov() * 252, weights)))
        sharpe = (portfolio_return - 0.01) / portfolio_vol
        return -sharpe

    num_assets = len(data.columns)
    bounds = tuple((0, 1) for _ in range(num_assets))
    constraints = {'type': 'eq', 'fun': lambda w: np.sum(w) - 1}
    initial_guess = np.repeat(1 / num_assets, num_assets)

    opt = minimize(neg_sharpe, initial_guess, args=(returns,), method='SLSQP', bounds=bounds, constraints=constraints)
    weights = np.round(opt.x, 4)

    portfolio_returns = returns.dot(weights)
    portfolio_cum = (1 + portfolio_returns).cumprod() - 1
    cumulative_returns = (1 + returns).cumprod() - 1

    annual_return = portfolio_returns.mean() * 252
    annual_vol = portfolio_returns.std() * np.sqrt(252)
    sharpe_ratio = (annual_return - 0.01) / annual_vol

    # === Display Allocation ===
    st.subheader("📌 Optimized Portfolio Allocation")
    alloc_df = pd.DataFrame({
        "Ticker": data.columns,
        "Weight": weights
    })
    st.dataframe(alloc_df, use_container_width=True)

    fig_alloc = px.pie(
        names=data.columns,
        values=weights,
        title="Optimized Allocation by Sharpe Ratio"
    )
    st.plotly_chart(fig_alloc, use_container_width=True)

    # === Cumulative Returns ===
    st.subheader("📈 Cumulative Returns")
    fig_cum = go.Figure()
    for col in data.columns:
        fig_cum.add_trace(go.Scatter(
            x=cumulative_returns.index,
            y=cumulative_returns[col],
            mode='lines',
            name=col,
            line=dict(width=1)
        ))

    fig_cum.add_trace(go.Scatter(
        x=portfolio_cum.index,
        y=portfolio_cum,
        mode='lines',
        name="Optimized Portfolio",
        line=dict(width=1, color='red')
    ))
    fig_cum.update_layout(title="Cumulative Returns Over Time")
    st.plotly_chart(fig_cum, use_container_width=True)

    # === Metrics ===
    st.subheader("📊 Portfolio Performance Metrics")
    st.markdown(f"- **Annual Return**: {annual_return:.2%}")
    st.markdown(f"- **Annual Volatility**: {annual_vol:.2%}")
    st.markdown(f"- **Sharpe Ratio**: {sharpe_ratio:.2f}")

    # === Suggested Stocks ===
    st.subheader("💡 Suggested Stocks to Improve Portfolio")
    suggestion_pool = [t for t in popular_tickers if t not in data.columns]

    suggestions = []
    for candidate in suggestion_pool:
        try:
            extended_data = yf.download(
                tickers=list(data.columns) + [candidate],
                start=start_date,
                end=end_date,
                auto_adjust=False
            )['Adj Close'].dropna(axis=1, how='any')

            extended_data = extended_data.fillna(method="ffill").dropna()
            extended_returns = extended_data.pct_change().dropna()

            num_assets_ext = len(extended_data.columns)
            bounds_ext = tuple((0, 1) for _ in range(num_assets_ext))
            constraints_ext = {'type': 'eq', 'fun': lambda w: np.sum(w) - 1}
            guess_ext = np.repeat(1 / num_assets_ext, num_assets_ext)

            opt_ext = minimize(
                neg_sharpe, guess_ext,
                args=(extended_returns,),
                method='SLSQP',
                bounds=bounds_ext,
                constraints=constraints_ext
            )

            weights_ext = opt_ext.x
            port_ext = extended_returns.dot(weights_ext)
            ret_ext = port_ext.mean() * 252
            vol_ext = port_ext.std() * np.sqrt(252)
            sharpe_ext = (ret_ext - 0.01) / vol_ext

            if sharpe_ext > sharpe_ratio:
                suggestions.append((candidate, round(sharpe_ext, 4), round(ret_ext, 4)))

        except Exception:
            continue

    if suggestions:
        df_suggestions = pd.DataFrame(suggestions, columns=["Ticker", "Sharpe Ratio", "Annual Return"])
        df_suggestions = df_suggestions.sort_values(by="Sharpe Ratio", ascending=False)
        st.dataframe(df_suggestions, use_container_width=True)
    else:
        st.info("No suggested tickers improved the Sharpe ratio based on current selection and date range.")
 
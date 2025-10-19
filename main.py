# stock_analysis.py
import pandas as pd
import matplotlib.pyplot as plt
import datetime
import plotly.graph_objects as go

# ----------------------------
# 1. Load and Clean Data
# ----------------------------
def load_stock_data(filename, ticker):
    df = pd.read_csv(filename,skiprows=range(0, 14), parse_dates=['date'])
    df.columns = ['date', 'open', 'high', 'low', 'close', 'volume']
    df['ticker'] = ticker
    return df

# Load each stock
nvidia_df = load_stock_data('data/MacroTrends_Data_Download_NVDA.csv', 'NVDA')
amd_df = load_stock_data('data/MacroTrends_Data_Download_AMD.csv', 'AMD')
apple_df = load_stock_data('data/MacroTrends_Data_Download_AAPL.csv', 'AAPL')

# ----------------------------
# 2. Intraday Growth Analysis (NVIDIA only)
# ----------------------------
nvidia_df['growth'] = nvidia_df['close'] - nvidia_df['open']
top_growth = nvidia_df.nlargest(5, 'growth')[['date', 'growth']]
bottom_growth = nvidia_df.nsmallest(5, 'growth')[['date', 'growth']]

print("Top 5 NVIDIA Intraday Gains:")
print(top_growth.to_string(index=False))
print("\nTop 5 NVIDIA Intraday Declines:")
print(bottom_growth.to_string(index=False))

# ----------------------------
# 3. Static Plots (Full History + 2020+)
# ----------------------------
plt.figure(figsize=(20, 10))
plt.plot(nvidia_df['date'], nvidia_df['close'], label='NVIDIA')
plt.plot(amd_df['date'], amd_df['close'], label='AMD')
plt.plot(apple_df['date'], apple_df['close'], label='Apple')
plt.title('Tech Stock Price Comparison (Full History)')
plt.xlabel('Date')
plt.ylabel('Close Price (USD)')
plt.legend()
plt.grid(True)
plt.tight_layout()
plt.savefig('tech_stocks_full_history.png')
plt.close()
# Filter from 2020 onward
start_date = '2020-01-01'
nvidia_2020 = nvidia_df[nvidia_df['date'] >= start_date]
amd_2020 = amd_df[amd_df['date'] >= start_date]
apple_2020 = apple_df[apple_df['date'] >= start_date]

plt.figure(figsize=(20, 10))
plt.plot(nvidia_2020['date'], nvidia_2020['close'], label='NVIDIA')
plt.plot(amd_2020['date'], amd_2020['close'], label='AMD')
plt.plot(apple_2020['date'], apple_2020['close'], label='Apple')
plt.title('Tech Stock Price Comparison (2020–2025)')
plt.xlabel('Date')
plt.ylabel('Close Price (USD)')
plt.legend()
plt.grid(True)
plt.tight_layout()
plt.savefig('tech_stocks_2020_2025.png')
plt.show()
# ----------------------------
# 4. Create Merged CSV
# ----------------------------
merged = (
    nvidia_df[['date', 'close']]
    .rename(columns={'close': 'NVDA_close'})
    .merge(amd_df[['date', 'close']].rename(columns={'close': 'AMD_close'}), on='date', how='inner')
    .merge(apple_df[['date', 'close']].rename(columns={'close': 'AAPL_close'}), on='date', how='inner')
    .sort_values('date')
    .reset_index(drop=True)
)

merged.to_csv('tech_stocks_merged.csv', index=False)
print("\n✅ Merged dataset saved as 'tech_stocks_merged.csv'")

# ----------------------------
# 5. Interactive Plotly Dashboard
# ----------------------------
# Use latest data date for dynamic "Last Month" range
latest_date = nvidia_2020['date'].max().date()
first_of_month = latest_date.replace(day=1)
last_month_end = first_of_month - datetime.timedelta(days=1)
last_month_start = last_month_end.replace(day=1)

fig = go.Figure()

fig.add_scatter(x=nvidia_2020['date'], y=nvidia_2020['close'], mode='lines', name='NVIDIA', line=dict(width=2))
fig.add_scatter(x=amd_2020['date'], y=amd_2020['close'], mode='lines', name='AMD', line=dict(width=2))
fig.add_scatter(x=apple_2020['date'], y=apple_2020['close'], mode='lines', name='Apple', line=dict(width=2))

fig.update_layout(
    title='NVIDIA vs. AMD vs. Apple: Stock Price Comparison (2020–2025)',
    xaxis_title='Date',
    yaxis_title='Close Price (USD)',
    hovermode='x unified',
    template='plotly_white',
    xaxis=dict(
        rangeslider_visible=True,
        rangeselector=dict(
            buttons=list([
                dict(count=1, label="1m", step="month", stepmode="backward"),
                dict(count=6, label="6m", step="month", stepmode="backward"),
                dict(count=1, label="1y", step="year", stepmode="backward"),
                dict(step="all", label="All")
            ])
        )
    ),
    legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="right", x=1)
)

# Save dashboard
fig.write_html('chart.html')
print("✅ Interactive dashboard saved as 'chart.html'")
print("Open 'chart.html' in your browser to explore!")

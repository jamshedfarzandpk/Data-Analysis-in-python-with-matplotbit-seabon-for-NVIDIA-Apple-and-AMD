import pandas as pd
import matplotlib.pyplot as plt
import datetime
import plotly.express as px

df = pd.read_csv('data/MacroTrends_Data_Download_NVDA.csv', skiprows=range(0, 14), parse_dates=['date'])

date_df = df[['date', 'close']]
date_df
date_df = date_df.set_index('date')
date_df.plot(title='NVIDIA Stock Price')
# Get the difference between `open` and `close` columns
biggest_growth_df = df.copy()
biggest_growth_df['growth'] = biggest_growth_df['close'] - biggest_growth_df['open']
biggest_growth_df = biggest_growth_df.sort_values('growth', ascending=False)
# biggest_growth_df = biggest_growth_df[['date', 'growth']]
biggest_growth_df['growth'] = biggest_growth_df['growth'].apply(lambda x: f"${x:.2f}")
biggest_growth_df.head(5)
# Display biggest decline
biggest_growth_df.tail(5)
nvidia_df = df.copy()
amd_df = pd.read_csv('data/MacroTrends_Data_Download_AMD.csv', skiprows=range(0, 14), parse_dates=['date'])
apple_df = pd.read_csv('data/MacroTrends_Data_Download_AAPL.csv', skiprows=range(0, 14), parse_dates=['date'])



plt.figure(figsize=(20, 10))
plt.title('Stock prices comparison (Nvidia, AMD, Apple) - Historical Data')
plt.xlabel('Date')
plt.ylabel('Close price')
plt.plot(nvidia_df['date'], nvidia_df['close'], label='Nvidia')
plt.plot(amd_df['date'], amd_df['close'], label='AMD')
plt.plot(apple_df['date'], apple_df['close'], label='Apple')
plt.legend()

plt.figure(figsize=(20, 10))
plt.title('Stock prices comparison (Nvidia, AMD, Apple) - 2020-2024')
plt.xlabel('Date')
plt.ylabel('Close price')
nvidia_filtered_df = nvidia_df[nvidia_df['date'] >= '2020-01-01']
amd_filtered_df = amd_df[amd_df['date'] >= '2020-01-01']
apple_filtered_df = apple_df[apple_df['date'] >= '2020-01-01']
plt.plot(nvidia_filtered_df['date'], nvidia_filtered_df['close'], label='Nvidia')
plt.plot(amd_filtered_df['date'], amd_filtered_df['close'], label='AMD')
plt.plot(apple_filtered_df['date'], apple_filtered_df['close'], label='Apple')
plt.legend()


today = datetime.date.today()
first = today.replace(day=1)
last_month = first - datetime.timedelta(days=1)

fig = px.line(title='Stock prices comparison (Nvidia, AMD, Apple)')
fig.add_scatter(x=nvidia_filtered_df['date'], y=nvidia_filtered_df['close'], mode='lines', name='Nvidia')
fig.add_scatter(x=amd_filtered_df['date'], y=amd_filtered_df['close'], mode='lines', name='AMD')
fig.add_scatter(x=apple_filtered_df['date'], y=apple_filtered_df['close'], mode='lines', name='Apple')
fig.update_layout(hovermode="x unified")  # Show all data on hover
# Add date range slider
fig.update_layout(xaxis_rangeslider_visible=True)
# Add date range buttons
fig.update_layout(
    updatemenus=[
        dict(
            buttons=list([
                dict(label="All time",
                     method="relayout",
                     args=["xaxis.range", [None, None]]),
                dict(label="Last year",
                     method="relayout",
                     args=["xaxis.range", ['2023-01-01', '2024-01-01']]),
                dict(label="Last month",
                     method="relayout",
                     args=["xaxis.range", [last_month.strftime("%Y-%m-01"), last_month.strftime("%Y-%m-%d")]]),
            ]),
            direction="down",
            showactive=True,
            xanchor="right",
            yanchor="top"
        ),
    ]
)
fig.show()

fig.write_html('data/chart.html')

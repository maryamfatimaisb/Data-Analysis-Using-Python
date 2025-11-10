import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import yfinance as yf

# Fetch Bitcoin data (last 5 years daily)
btc = yf.Ticker("BTC-USD")
df = btc.history(period="5y")

# Basic info and clean up
df = df.reset_index()
df = df[['Date', 'Open', 'High', 'Low', 'Close', 'Volume']]
df['Date'] = pd.to_datetime(df['Date'])

# Add daily returns
df['Daily Return'] = df['Close'].pct_change()

# Summary statistics
summary_stats = df.describe()

# Plot closing price over time
plt.figure(figsize=(14,6))
sns.lineplot(data=df, x='Date', y='Close')
plt.title('Bitcoin Closing Price Over Last 5 Years')
plt.ylabel('Price (USD)')
plt.xlabel('Date')
plt.show()

# Plot daily returns distribution
plt.figure(figsize=(10,5))
sns.histplot(df['Daily Return'].dropna(), bins=100, kde=True)
plt.title('Distribution of Daily Returns')
plt.show()

# Plot yearly average closing price
df['Year'] = df['Date'].dt.year
yearly_avg = df.groupby('Year')['Close'].mean().reset_index()

plt.figure(figsize=(10,5))
sns.barplot(data=yearly_avg, x='Year', y='Close', palette='viridis')
plt.title('Average Bitcoin Closing Price by Year')
plt.ylabel('Average Price (USD)')
plt.show()

# Save the processed data
df.to_csv('bitcoin_market_data.csv', index=False)

print("Summary statistics:\n", summary_stats)
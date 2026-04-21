import yfinance as yf
import pandas as pd
import matplotlib.pyplot as plt

ticker = "AAPL"
data = yf.download(ticker, start="2023-01-01", end="2025-01-01")

df = data[['Close']].copy()
df.dropna(inplace=True)

df['SMA20'] = df['Close'].rolling(window=20).mean()
df['SMA50'] = df['Close'].rolling(window=50).mean()

df['Signal'] = 0
df.loc[df['SMA20'] > df['SMA50'], 'Signal'] = 1

df['Action'] = df['Signal'].diff()

df['Market_Return'] = df['Close'].pct_change()
df['Strategy_Return'] = df['Market_Return'] * df['Signal'].shift(1)

plt.figure(figsize=(12,6))
plt.plot(df['Close'], label='Ціна', alpha=0.5)
plt.plot(df['SMA20'], label='SMA20')
plt.plot(df['SMA50'], label='SMA50')

plt.plot(df[df['Action'] == 1].index,
         df['SMA20'][df['Action'] == 1],
         '^', markersize=10, label='BUY')

plt.plot(df[df['Action'] == -1].index,
         df['SMA20'][df['Action'] == -1],
         'v', markersize=10, label='SELL')

plt.title(f"Торгова стратегія для {ticker}")
plt.legend()
plt.show()

print(f"Прибуток: {df['Strategy_Return'].sum() * 100:.2f}%")
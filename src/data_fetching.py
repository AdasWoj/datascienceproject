import yfinance as yf
import pandas as pd
import os

tickers = ["SPY", "^VIX", "XLK", "XLF", "XLV", "XLE"]

df = yf.download(tickers, start="2010-01-01", end="2026-11-01", group_by='ticker', auto_adjust=True, progress=False)

if df.empty:
    raise ValueError("No data downloaded")

save_directory = "data/raw"
ohlcv_path = f"{save_directory}/SP500_Market_OHLCV_Data.csv"
close_path = f"{save_directory}/SP500_Market_Close_Data.csv"

os.makedirs(save_directory, exist_ok = True)

df.to_csv(ohlcv_path)

df_close = pd.DataFrame({
    'SPY': df['SPY']['Close'],
    'VIX': df['^VIX']['Close'],
    'XLK': df['XLK']['Close'],
    'XLF': df['XLF']['Close'],
    'XLV': df['XLV']['Close'],
    'XLE': df['XLE']['Close']
})

print("Missing values:")
print(df_close.isna().sum())

non_trading_dates = pd.to_datetime([
    "2026-05-25",
    "2026-09-07"
])

df_close = df_close.drop(index=non_trading_dates,errors="ignore")

if df_close.isna().any().any():
    raise ValueError("Unexpected missing market data")

df_close.to_csv(close_path)

print(df_close.head())
print("Number of observations: ", len(df_close))
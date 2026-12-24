import yfinance as yf
import matplotlib.pyplot as plt
#displaying multiple stock prices (apple, meta, amazon)

aapl = yf.Ticker("AAPL")
meta = yf.Ticker("META")
amzn = yf.Ticker("AMZN")

tickers = [aapl, meta, amzn]

for ticker in tickers:
    if ticker.info['regularMarketChangePercent'] <0: (print("🔴", ticker.info['currentPrice'],ticker.info['regularMarketChangePercent'], ticker.info['symbol']))
    else: print("🟢", ticker.info['currentPrice'],ticker.info['regularMarketChangePercent'], ticker.info['symbol'])




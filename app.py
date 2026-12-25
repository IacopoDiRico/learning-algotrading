import streamlit as st
#streamlit hosts the code on the web
import yfinance as yf

st.title ("Iacopo's Dashboard")

#stocktickers
aapl = yf.Ticker("AAPL")
meta = yf.Ticker("META")
amzn = yf.Ticker("AMZN")
#cryptotickers
btc = yf.Ticker("BTC-USD")

tickers = [aapl, meta, amzn]
cryptoTickers= [btc]

#use metric over write so it adds color and better formatting to the numbers 
st.metric(btc.info['symbol'], btc.info['regularMarketPrice'], btc.info['regularMarketChangePercent'])

for ticker in tickers:
    if ticker.info['regularMarketChangePercent'] <0: (st.metric("🔴", ticker.info['currentPrice'],ticker.info['regularMarketChangePercent'], ticker.info['symbol']))
    else: st.metric("🟢", ticker.info['currentPrice'],ticker.info['regularMarketChangePercent'], ticker.info['symbol'])








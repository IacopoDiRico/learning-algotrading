import streamlit as st
import yfinance as yf

st.title ("Iacopo's Dashboard")
btc = yf.Ticker("BTC-USD")

st.metric(btc.info['symbol'], btc.info['regularMarketPrice'], btc.info['regularMarketChangePercent'])






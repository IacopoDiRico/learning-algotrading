import streamlit as st
#streamlit hosts the code on the web
import yfinance as yf

st.title ("Iacopo's Dashboard")
#reruns the code so it keeps refreshing
@st.fragment(run_every="1s")
#added as a function so it works
def live_prices():
    #stocktickers
    aapl = yf.Ticker("AAPL")
    meta = yf.Ticker("META")
    amzn = yf.Ticker("AMZN")
    #cryptotickers
    btc = yf.Ticker("BTC-USD")
    eth = yf.Ticker("ETH-USD")

    tickers = [aapl, meta, amzn]
    cryptoTickers= [btc,eth]

    #use metric over write so it adds color and better formatting to the numbers 
    # (example) st.metric(btc.info['symbol'], btc.info['regularMarketPrice'], btc.info['regularMarketChangePercent'])

    st.write('Crypto watchlist')
    #yf uses marketprice for crypto not current price
    for cryptoTicker in cryptoTickers:
        if cryptoTicker.info['regularMarketChangePercent'] <0: (st.metric(cryptoTicker.info['symbol'],cryptoTicker.info['regularMarketPrice'],cryptoTicker.info['regularMarketChangePercent']))
        else: st.metric(cryptoTicker.info['symbol'], cryptoTicker.info['regularMarketPrice'],cryptoTicker.info['regularMarketChangePercent'])


    st.write('Stock watchlist')
    for ticker in tickers:
        if ticker.info['regularMarketChangePercent'] <0: (st.metric(ticker.info['symbol'],ticker.info['currentPrice'],ticker.info['regularMarketChangePercent']))
        else: st.metric(ticker.info['symbol'], ticker.info['currentPrice'],ticker.info['regularMarketChangePercent'])

live_prices()





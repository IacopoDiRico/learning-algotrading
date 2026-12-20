import yfinance as yf 
stock = yf.Ticker("AMZN")

data1= stock.info


print(data1)



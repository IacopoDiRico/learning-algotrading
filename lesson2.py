import yfinance as yf 
stock = yf.Ticker("AMZN")

data1= stock.info

#printed all the data from the amazon stock (like city etc)
print(data1) 
#prints 5days of apple prices (open close high low volume)

recent_data = yf.download("AAPL", period="5d")
print(recent_data)



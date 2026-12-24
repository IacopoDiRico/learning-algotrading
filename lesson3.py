import yfinance as yf
import matplotlib.pyplot as plt


#print 5 years of prices for apple 
aapl = yf.Ticker("AAPL")
data2= aapl.history(period="5y")
print (data2.to_string)

#plots a graph

data2['Close'].plot(title="Apple (AAPL) stock price chart")
plt.xlabel("Date")
plt.ylabel("Close Price (USD)")
plt.show()



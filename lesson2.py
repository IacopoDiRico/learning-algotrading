import yfinance as yf 
import matplotlib.pyplot as plt

    #stock = yf.Ticker("AAPL")

     #   data1= stock.info

        #printed all the data from the amazon stock (like city etc)
      #  print(data1) 
        #prints 5days of apple prices (open close high low volume)
      #  recent_data = yf.download("AAPL", period="5d")
      #  print(recent_data)

#print 5 years of prices for apple 
aapl = yf.Ticker("AAPL")
data2= aapl.history(period="5y")
print (data2.to_string)

#plots a graph

data2['Close'].plot(title="Apple (AAPL) stock price chart")
plt.xlabel("Date")
plt.ylabel("Close Price (USD)")

plt.show()

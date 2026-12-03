#Run "pip install yfinance" in a terminal

import yfinance as yf


list = ["GOOGL", "AAPL", "NIKE", "AMZN", "TSLA", "MSFT","SPCX","MDB","NVDA","RBLX","META"]

numb = int(input("Enter a number between 0 and 10 to select a stock: "))

stock = yf.Ticker(list[numb])
current_price = stock.history(period="1d")["Close"].iloc[-1]
info = stock.info

print(info["longName"])
print(info["website"])
print(list[numb] + "Current Price:", current_price)
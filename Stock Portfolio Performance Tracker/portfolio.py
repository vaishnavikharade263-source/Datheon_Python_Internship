import yfinance as yf
import csv
with open("portfolio_summary.csv","w",newline="") as fo:
    w=csv.writer(fo)
    w.writerow(["Ticker","Company","Buyprice","Number of Shares","Amount Invest","Current Price","Current Value","Result","Result percentage"])
    while True:
        ticker=input("Enter ticker:")
        ticker=ticker.strip().upper()
        if ticker == "DONE":
            break
        buyprice=float(input("Enter buying price:"))
        nshares=int(input("Enter number of shares:"))
        amtinvest=buyprice*nshares
        stock=yf.Ticker(ticker)
        hist=stock.history(period="1d")
        if hist.empty:
            print("Invalid input. No price found for this ticker.")
            continue
        currprice=hist["Close"].iloc[-1]
        print("Current price:",currprice)
        currvalue=currprice*nshares
        result=currvalue-amtinvest
        resultpct=(result/amtinvest)*100
        company = ""
        with open("constituents.csv") as fi:
            r=csv.DictReader(fi)
            for row in r:
                if row["Symbol"]==ticker:
                    company = row["Security"]
                    break
        if not company:
            print("Invalid input.")
        else:
            w.writerow([ticker,company,buyprice,nshares,amtinvest,currprice,currvalue,result,resultpct])

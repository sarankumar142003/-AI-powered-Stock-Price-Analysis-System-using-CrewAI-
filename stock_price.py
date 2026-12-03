import yfinance as yf
from crewai.tools import tool

@tool("Live Stock Information tool ")
def get_stock_price(stock_symbol : str) ->str:
    """
    Retrieves live stock market information for a given stock symbol using Yahoo Finance.

    Args:
        stock_symbol (str): The stock ticker symbol (e.g., AAPL, TSLA, MSFT, RELIANCE.NS).

    Returns:
        str: A summary of the following stock information:
            - Stock Symbol: The ticker symbol of the company.
            - Current Price: The latest available stock price.
            - Percentage Change: The daily percentage change in stock price.
            - Currency: The currency in which the stock is traded.
            - And other key data
    """
    stock=yf.Ticker(stock_symbol)
    info= stock.info


    current_price = info.get("regularMarketPrice")
    change = info.get("regularMarketChange")
    change_percent = info.get("regularMarketChangePercent") or 0
    currency = info.get("currency", "USD")

    if current_price is None:
        return f"could not featch the price for{stock_symbol},please check the symbol"
    return (
        f"stock :{stock_symbol.upper()}\n"
        f"current_price:{current_price}{currency}\n"
        f"changes:{change}({round(change_percent,2)}%))" 
    )


# print(get_stock_price.run("AAPL"))
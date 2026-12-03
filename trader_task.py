from agent.trader_agent import trader_agent
from crewai.task import Task

get_trader=Task(
    description="""
    "Use live market data and stock performance indicators for {stock_symbol} to make a strategic trading decision. "
    Review the stock analysis report.
    Based on the stock price and market trend,
    decide whether to Buy, Sell, or Hold the stock.
    Give a simple reason for your decision.
    """,

    expected_output="""
    Provide the trading decision in bullet points:
    - Stock Symbol
    - Trading Decision (Buy / Sell / Hold)
    - Reason for Decision
    - Market Risk
    - Final Suggestion
    """,

    agent=trader_agent,
)
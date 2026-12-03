from  crewai.task import Task
from agent.analyst_agent import analyst_agent

get_analyst = Task(
    description="""
    Analyze the stock information for {stock_symbol}.
    Check the current price, percentage change and currency.
    Explain whether the stock price is increasing or decreasing.
    """,

    expected_output="""
    Provide the stock analysis in bullet points:
    - Stock Symbol
    - Current Price
    - Percentage Change
    - Currency
    - Market Trend
    - Final Analysis
    """,
    agent=analyst_agent
)
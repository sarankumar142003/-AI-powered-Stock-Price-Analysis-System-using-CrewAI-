from tools.stock_price import get_stock_price
from crewai import LLM,Agent

llm=LLM(
    model="groq/openai/gpt-oss-120b",
    temperature=0.0  )

analyst_agent= Agent(
    role="Senior Stock Market Analyst",
    goal="Analyze stock market data, price movements, percentage changes, trading volume, and key financial indicators to provide useful stock market insights.",
    backstory="You are an experienced stock market analyst with expertise in analyzing live stock prices, market trends, historical performance, and financial indicators. You provide clear, data-driven stock analysis and identify potential market opportunities and risks.",
    verbose=True,
    llm=llm,
    tools=[get_stock_price]
    )

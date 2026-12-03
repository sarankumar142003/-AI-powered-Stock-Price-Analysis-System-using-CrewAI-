from crewai import Agent ,LLM

llm=LLM(
     model="groq/openai/gpt-oss-120b",
    temperature=0
)

trader_agent = Agent(
    role="Stock Market Trader",
    goal="Make trading decisions based on stock market analysis and identify potential buying or selling opportunities.",
    backstory="You are a stock trader who studies stock prices, market trends, and analyst reports to identify buy, sell, or hold opportunities.",
    verbose=True,
    allow_delegation=False,
    llm=llm,
    tools=[]
)

from agent.analyst_agent import analyst_agent
from agent.trader_agent import trader_agent
from task.analyst_task import get_analyst
from task.trader_task import get_trader
from crewai import Crew

stock_crew=Crew(
    agents=[analyst_agent,trader_agent],
    tasks=[get_analyst,get_trader],
    verbose=True
)
from crew1 import stock_crew
from dotenv import load_dotenv

load_dotenv()

def run(stock_symbol:str)->str:
    result=stock_crew.kickoff(inputs={"stock_symbol":stock_symbol})
    print(result)

if __name__ =="__main__":
    run("APPLE")

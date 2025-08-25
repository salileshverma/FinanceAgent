from phi.agent import Agent
from phi.tools.yfinance import YFinanceTools
from phi.model.groq import Groq

import os
from dotenv import load_dotenv
load_dotenv()

groq_api_key = os.getenv("GROQ_API_KEY")

print("Groq API Key:", groq_api_key)

# Create Groq model instance
groq_model = Groq(
    id="meta-llama/llama-4-scout-17b-16e-instruct",
    api_key=groq_api_key,
)


finance_agent = Agent(
    name="Finance Agent",
    model=groq_model,
    tools=[YFinanceTools(stock_price=True, analyst_recommendations=True, company_info=True, company_news=True)],
    instructions=["Use tables to display data"],
    show_tool_calls=True,
    markdown=True,
)
finance_agent.print_response("what stock should i buy among nvidia and tesla", stream=True)
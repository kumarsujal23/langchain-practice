from langchain_huggingface import ChatHuggingFace,HuggingFaceEndpoint
from dotenv import load_dotenv
from langchain_community.tools import DuckDuckGoSearchRun
from langchain_classic.agents import create_react_agent,AgentExecutor
from langchain_classic import hub
import requests
from langchain_core.tools import tool

load_dotenv()

@tool
def get_weather_data(city: str) -> str:
  """
  This function fetches the current weather data for a given city
  """
  url = f'https://api.weatherstack.com/current?access_key=YOUR_API&query={city}'

  response = requests.get(url)

  return response.json()
llm=HuggingFaceEndpoint(repo_id="Qwen/Qwen3-Coder-Next",task="text-generation")
model=ChatHuggingFace(llm=llm)
search_tool=DuckDuckGoSearchRun()
prompt = hub.pull("hwchase17/react")
agent = create_react_agent(
    llm=model,
    tools=[search_tool,get_weather_data],
    prompt=prompt
)
agent_executor = AgentExecutor(
    agent=agent,
    tools=[search_tool,get_weather_data],
    verbose=True
)
response = agent_executor.invoke({"input": "Find the capital of Madhya Pradesh, then find it's current weather condition"})
print(response)
#ReAct: design pattern used in agents that stands for reasoning + action ( Thought,action and observation in loop then final answer)
#agent: jo sochega,samjhega and kaun se tools use karna hai and so on
#agent_executor:jo agent ka baat maanke task execute karega
#agentExecutor orchestrates the entire loop
from langchain_huggingface import ChatHuggingFace,HuggingFaceEndpoint
from dotenv import load_dotenv
from langchain_community.tools import DuckDuckGoSearchRun
from langchain_classic.agents import create_react_agent,AgentExecutor
from langchain_classic import hub # hub is github of prompts

load_dotenv()

llm=HuggingFaceEndpoint(repo_id="Qwen/Qwen3-Coder-Next",task="text-generation")
model=ChatHuggingFace(llm=llm)
search_tool=DuckDuckGoSearchRun()
prompt = hub.pull("hwchase17/react")
agent = create_react_agent(
    llm=model,
    tools=[search_tool],
    prompt=prompt
)
agent_executor = AgentExecutor(
    agent=agent,
    tools=[search_tool],
    verbose=True
)
response = agent_executor.invoke({"input": "give three ways to reach delhi ,india"})
print(response)
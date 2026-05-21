from langchain_huggingface import ChatHuggingFace,HuggingFaceEndpoint
from dotenv import load_dotenv
from langchain_core.tools import tool
from langchain_core.messages import HumanMessage

load_dotenv()

llm=HuggingFaceEndpoint(repo_id="Qwen/Qwen3-Coder-Next",task="text-generation")
model=ChatHuggingFace(llm=llm)

@tool
def multiply(a: int, b: int) -> int:
  """Given 2 numbers a and b this tool returns their product"""
  return a * b
llm_with_tools = model.bind_tools([multiply])# ToolBinding
#print(llm_with_tools.invoke('Hi how are you'))
query = HumanMessage('can you multiply 3 with 1000')
messages=[query]
result=llm_with_tools.invoke(messages)
messages.append(result)
#print(messages)
tool_res=multiply.invoke(result.tool_calls[0])
#print(tool_res)
messages.append(tool_res)
print(llm_with_tools.invoke(messages))


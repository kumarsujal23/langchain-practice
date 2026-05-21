from langchain_huggingface import ChatHuggingFace, HuggingFaceEndpoint
from langchain_core.messages import SystemMessage,HumanMessage,AIMessage
from dotenv import load_dotenv

load_dotenv()

llm=HuggingFaceEndpoint(repo_id="meta-llama/Llama-3.1-8B-Instruct",task="text-generation")
model=ChatHuggingFace(llm=llm)

chat_history=[SystemMessage(content="You are a helpful assistant")]

while True:
    prompt=input("YOU:")
    if prompt=="exit":
        break
    chat_history.append(HumanMessage(content=prompt))
    res=model.invoke(chat_history)
    print(f"AI:{res.content}")
    chat_history.append(AIMessage(content=res.content))


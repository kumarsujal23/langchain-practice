from langchain_huggingface import ChatHuggingFace, HuggingFaceEndpoint
from langchain_core.messages import SystemMessage, HumanMessage, AIMessage
from dotenv import load_dotenv
import streamlit as st

load_dotenv()

llm = HuggingFaceEndpoint(
    repo_id="meta-llama/Llama-3.1-8B-Instruct",
    task="text-generation"
)
model = ChatHuggingFace(llm=llm)

st.title("💬 Chatbot")

if "chat_history" not in st.session_state:
    st.session_state.chat_history = [
        SystemMessage(content="You are a helpful assistant")
    ]


for msg in st.session_state.chat_history[1:]: 
    if isinstance(msg, HumanMessage):
        st.chat_message("user").write(msg.content)
    elif isinstance(msg, AIMessage):
        st.chat_message("assistant").write(msg.content)


prompt = st.chat_input("Type your message...")

if prompt:
    
    st.session_state.chat_history.append(HumanMessage(content=prompt))
    st.chat_message("user").write(prompt)
    response = model.invoke(st.session_state.chat_history)
    st.chat_message("assistant").write(response.content)
    st.session_state.chat_history.append(AIMessage(content=response.content))
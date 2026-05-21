from langchain_huggingface import ChatHuggingFace,HuggingFaceEndpoint
from dotenv import load_dotenv

import streamlit as st

load_dotenv()

llm=HuggingFaceEndpoint(repo_id="Qwen/Qwen3-Coder-Next",task="text-generation")
model=ChatHuggingFace(llm=llm)
# response=model.invoke("tell about IIT Kharagpur in short")
# print(response.content)

st.header('Research Tool')
user_in=st.text_input("Enter the Prompt")
if st.button("Summarize"):
    result=model.invoke(user_in)
    st.write(result.content)
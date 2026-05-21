from langchain_huggingface import ChatHuggingFace,HuggingFaceEndpoint
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import JsonOutputParser
from dotenv import load_dotenv

import streamlit as st

load_dotenv()

llm=HuggingFaceEndpoint(repo_id="Qwen/Qwen3-Coder-Next",task="text-generation")
model=ChatHuggingFace(llm=llm)

parser= JsonOutputParser() # here we can't decide the schema of json, llm itself decides

# template=PromptTemplate(
#     template="Give me name, age and city of a fictional person. \n{format_int}",
#     input_variables=[],
#     partial_variables={'format_int':parser.get_format_instructions()}
# )
template=PromptTemplate(
    template="Give me 5 facts about {topic} . \n{format_int}",
    input_variables=['topic'],
    partial_variables={'format_int':parser.get_format_instructions()}
)

# prompt=template.format()
# # print(prompt)
# result=model.invoke(prompt)
# final_res=parser.parse(result.content)
# chain= template | model | parser
# final_res=chain.invoke({})# {} as we have not given any input
# print(final_res)

chain= template | model | parser
final_res=chain.invoke({'topic':'life and death'})# {} as we have not given any input
print(final_res)

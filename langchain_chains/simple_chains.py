from langchain_huggingface import ChatHuggingFace, HuggingFaceEndpoint
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser

load_dotenv()
llm=HuggingFaceEndpoint(repo_id="Qwen/Qwen3-Coder-Next",task="text-generation")
model=ChatHuggingFace(llm=llm)

prompt=PromptTemplate(template="Genarate 5 interesting facts about {topic}",
                      input_variables=['topic'])
parser=StrOutputParser()
chains = prompt | model | parser
result=chains.invoke({'topic':'cricket'})
print(result)


from langchain_huggingface import HuggingFaceEndpoint, ChatHuggingFace
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from dotenv import load_dotenv
load_dotenv()

llm=HuggingFaceEndpoint(repo_id="Qwen/Qwen3-Coder-Next",task="text-generation")
model=ChatHuggingFace(llm=llm)

prompt1=PromptTemplate(template="Genarate a detailed report on {topic}",
                      input_variables=['topic'])
prompt2=PromptTemplate(template="Genarate a 5 pointer summary from following text {text}",
                      input_variables=['text'])

parser=StrOutputParser()
chains= prompt1 | model | parser | prompt2 | model | parser
result=chains.invoke({'topic':'unemployment in india'})
print(result)

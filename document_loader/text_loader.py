from langchain_huggingface import ChatHuggingFace,HuggingFaceEndpoint
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_community.document_loaders import TextLoader
from dotenv import load_dotenv

load_dotenv()

llm=HuggingFaceEndpoint(repo_id="Qwen/Qwen3-Coder-Next",task="text-generation")
model=ChatHuggingFace(llm=llm)
prompt = PromptTemplate(
    template='Write a summary for the following poem - \n {poem}',
    input_variables=['poem']
)

parser = StrOutputParser()
chain= prompt | model | parser
loader=TextLoader('cricket.txt',encoding='utf-8')
docs=loader.load()
print(len(docs))

print(docs[0].page_content)

print(docs[0].metadata)
print(chain.invoke({'poem':docs[0].page_content}))



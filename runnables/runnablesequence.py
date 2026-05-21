from langchain_huggingface import ChatHuggingFace,HuggingFaceEndpoint
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnableSequence
from dotenv import load_dotenv

load_dotenv()

llm=HuggingFaceEndpoint(repo_id="Qwen/Qwen3-Coder-Next",task="text-generation")
model=ChatHuggingFace(llm=llm)

prompt=PromptTemplate(
    template='write a joke about {topic} ',
    input_variables=['topic']
)
parser=StrOutputParser()
# chain1=RunnableSequence(prompt,model,parser)
# print(chain1.invoke({'topic':'india'}))
prompt2=PromptTemplate(
    template='explain the joke -{text}',
    input_variables=['text']
)
chain2=RunnableSequence(prompt,model,parser,prompt2,model,parser)
print(chain2.invoke({'topic':'india'}))

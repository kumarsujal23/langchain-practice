from langchain_huggingface import ChatHuggingFace,HuggingFaceEndpoint
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnableParallel,RunnableSequence,RunnablePassthrough
from dotenv import load_dotenv

load_dotenv()

llm=HuggingFaceEndpoint(repo_id="Qwen/Qwen3-Coder-Next",task="text-generation")
model=ChatHuggingFace(llm=llm)
prompt1 = PromptTemplate(
    template='Write a joke about {topic}',
    input_variables=['topic']
)
prompt2 = PromptTemplate(
    template='Explain the following joke - {text}',
    input_variables=['text']
)
parser=StrOutputParser()
joke_chain=RunnableSequence(prompt1,model,parser)
par_chain=RunnableParallel({
    'joke':RunnablePassthrough(),
    'explanation':RunnableSequence(prompt2,model,parser)
})
final_chain=RunnableSequence(joke_chain,par_chain)
print(final_chain.invoke({'topic':'students'}))
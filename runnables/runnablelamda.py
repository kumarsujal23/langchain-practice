from langchain_huggingface import ChatHuggingFace,HuggingFaceEndpoint
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnableParallel,RunnableSequence,RunnablePassthrough,RunnableLambda
from dotenv import load_dotenv

load_dotenv()

def word_count(text):
    return len(text.split())

llm=HuggingFaceEndpoint(repo_id="Qwen/Qwen3-Coder-Next",task="text-generation")
model=ChatHuggingFace(llm=llm)

parser=StrOutputParser()

prompt1 = PromptTemplate(
    template='Write a joke about {topic}',
    input_variables=['topic']
)
joke_chain=RunnableSequence(prompt1,model,parser)

par_chain=RunnableParallel({
    'joke':RunnablePassthrough(),
    'count':RunnableLambda(word_count)
})
final_chain=RunnableSequence(joke_chain,par_chain)
print(final_chain.invoke({'topic':'girls'}))
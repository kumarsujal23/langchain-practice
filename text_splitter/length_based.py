from langchain_text_splitters import CharacterTextSplitter
text="""
Artificial Intelligence (AI) is a technology that enables machines and computers to perform tasks that typically require 
human intelligence. It helps systems learn from data, recognize patterns and make decisions to solve complex problems. 
It is used in healthcare, finance, e-commerce and transportation offering personalized recommendations and enabling 
self-driving cars.
Core Concepts of AI
AI is based on core concepts and technologies that enable machines to learn, reason and make decisions on their own. 
Let's see some of the concepts:
1. Machine Learning (ML)
Machine Learning is a subset of artificial intelligence (AI) that focuses on building systems that can learn from and 
make decisions based on data. Instead of being explicitly programmed to perform a task, a machine learning model uses 
algorithms to identify patterns within data and improve its performance over time without human intervention.
"""
splitter = CharacterTextSplitter(
    chunk_size=100,
    chunk_overlap=0,
    separator=''
)
result = splitter.split_text(text)
print(result)
print(len(result))

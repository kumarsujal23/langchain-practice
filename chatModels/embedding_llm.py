from langchain_huggingface import HuggingFaceEmbeddings
import logging
logging.getLogger("transformers").setLevel(logging.ERROR)
embedding = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)

docs = ["Delhi is the capital of India", "Paris is in France"]

vectors = embedding.embed_documents(docs)

print(len(vectors))       
print(len(vectors[0]))     
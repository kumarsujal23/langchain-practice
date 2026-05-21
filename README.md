# LangChain Practice 🚀

This repository contains my hands-on practice, experiments, and learning implementations using LangChain and related LLM technologies.

The goal of this repository is to explore different LangChain concepts practically while building small modular examples and workflows.

---

# Topics Covered

- Chat Models
- LangChain Agents
- Tool Calling
- Vector Stores
- ChromaDB
- Retrievers
- Runnables
- Output Parsers
- Structured Output
- Document Loaders
- Text Splitters
- LangChain Chains
- Hugging Face Integrations
- Embeddings
- Retrieval Pipelines

---

# Project Structure

```bash
langchain_practice/
│
├── agents/
├── chatModels/
├── document_loader/
├── langchain_chains/
├── langchain_tools/
├── output_parser/
├── retriever/
├── runnables/
├── structured_output/
├── sujalnew/
├── text_splitter/
├── vectorstore/
│   └── my_chroma_db/
│
├── chroma_use.py
├── requirements.txt
├── .env
└── README.md
```

---

# Tech Stack

- Python
- LangChain
- Hugging Face
- ChromaDB
- OpenAI APIs
- Sentence Transformers
- Vector Embeddings

---

# Setup Instructions

## 1. Clone the Repository

```bash
git clone https://github.com/YOUR_USERNAME/langchain-practice.git
cd langchain-practice
```

---

## 2. Create Virtual Environment

### Windows

```bash
python -m venv env
env\Scripts\activate
```

### Linux / Mac

```bash
python3 -m venv env
source env/bin/activate
```

---

## 3. Install Dependencies

```bash
pip install -r requirements.txt
```

---

## 4. Create `.env` File

Create a `.env` file in the root directory and add your API keys.

Example:

```env
OPENAI_API_KEY=your_api_key
HUGGINGFACEHUB_API_TOKEN=your_token
```

---

# Notes

- This repository is mainly created for learning and practicing LangChain concepts.
- Most examples are modular and beginner-friendly.
- Some files may contain experimental implementations while learning different GenAI workflows.

---

# Important

The following files/folders are ignored using `.gitignore`:

- `.env`
- `env/`
- `__pycache__/`
- `my_chroma_db/`
- temporary/cache files

This ensures sensitive information and unnecessary files are not uploaded publicly.

---

# Credits

A major part of the learning inspiration and understanding comes from:

## CampusX YouTube Channel

Special thanks to CampusX for creating high-quality content on:

- Generative AI
- LangChain
- RAG
- Agents
- LLM Applications
- AI Engineering

Their tutorials helped a lot in understanding practical implementation concepts.

---

# Future Improvements

- Build complete RAG applications
- Add conversational memory
- Add LangGraph workflows
- Integrate local LLMs
- Add evaluation pipelines
- Deploy projects using FastAPI/Streamlit

---

# Author

Kumar Sujal

---

# License

This project is for educational and learning purposes.
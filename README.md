# RAG Chatbot

This is a simple **RAG (Retrieval-Augmented Generation) chatbot** project built to understand how RAG works.

The chatbot reads data from a text file, finds the most relevant parts using embeddings, and then generates answers using a local LLM.

---

## What this project does

- Reads content from a text file (`data.txt`)
- Splits the text into smaller chunks
- Converts text into embeddings
- Stores embeddings using FAISS
- Retrieves relevant content for a question
- Generates answers using a local Ollama model
- Provides a basic chatbot UI using Streamlit

---

## Technologies used

- Python
- LangChain
- Ollama
- FAISS
- Sentence Transformers
- Streamlit

---

## How to run the project

1. Activate virtual environment
```bash
venv\Scripts\activate

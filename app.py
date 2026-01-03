from langchain_ollama import OllamaLLM
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_community.vectorstores import FAISS
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_core.documents import Document
import streamlit as st


@st.cache_resource
def load_retriever():
    with open("data.txt", "r", encoding="utf-8") as f:
        text = f.read()

    docs = [Document(page_content=text)]

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=300,
        chunk_overlap=50
    )
    chunks = splitter.split_documents(docs)

    embeddings = HuggingFaceEmbeddings(
        model_name="sentence-transformers/all-MiniLM-L6-v2"
    )

    vectorstore = FAISS.from_documents(chunks, embeddings)
    return vectorstore.as_retriever(search_kwargs={"k": 2})


def answer_question(question: str) -> str:
    retriever = load_retriever()

    docs = retriever.invoke(question)
    context = "\n".join(d.page_content for d in docs)

    llm = OllamaLLM(model="qwen2:1.5b")

    prompt = f"""
    Answer the question using ONLY the context below.

    Context:
    {context}

    Question:
    {question}
    """

    return llm.invoke(prompt)

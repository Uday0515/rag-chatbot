import streamlit as st
from app import answer_question

st.title("RAG Chatbot")

question = st.text_input("Ask a question")

if st.button("Ask"):
    if question:
        answer = answer_question(question)
        st.subheader("Answer")
        st.write(answer)

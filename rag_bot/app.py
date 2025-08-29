import streamlit as st
from rag_bot import RAGBot

st.set_page_config(page_title="RAG Bot", layout="centered")
st.title("📄 RAG Bot with Hugging Face + Chroma")

bot = RAGBot()

uploaded_file = st.file_uploader("Upload your document (TXT only)", type=["txt"])
if uploaded_file:
    text = uploaded_file.read().decode("utf-8")
    chunks = [text[i:i+500] for i in range(0, len(text), 500)]
    bot.add_document(chunks)
    st.success("Document embedded successfully!")

if uploaded_file:
    query = st.text_input("Ask a question based on the document")
    if query:
        answer = bot.query(query)
        st.markdown(f"**Answer:** {answer}")

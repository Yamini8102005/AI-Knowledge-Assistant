from pypdf import PdfReader
import faiss
import numpy as np
import streamlit as st
import google.generativeai as genai
import os
from dotenv import load_dotenv
from langchain_text_splitters import RecursiveCharacterTextSplitter
from sentence_transformers import SentenceTransformer
# -----------------------------
# Streamlit UI
# -----------------------------
st.title("📚 AI Knowledge Assistant")
st.write("Ask questions from one or more PDFs using Gemini + FAISS")
# -----------------------------
# Gemini API
# -----------------------------
load_dotenv()
genai.configure(api_key=os.getenv("GEMINI_API_KEY"))
model = genai.GenerativeModel("gemini-2.5-flash")
# -----------------------------
# User Name
# -----------------------------
name = st.text_input("Enter your name")
if name:
    st.write(f"Hello, {name}! 👋")
# -----------------------------
# Upload PDFs
# -----------------------------
uploaded_files = st.file_uploader(
    "Upload PDFs",
    type="pdf",
    accept_multiple_files=True
)
if uploaded_files:
    st.success(f"{len(uploaded_files)} PDF(s) uploaded successfully!")
    for uploaded_file in uploaded_files:
        st.write(f"📄 {uploaded_file.name}")
    # -----------------------------
    # Splitter
    # -----------------------------
    text_splitter = RecursiveCharacterTextSplitter(
        chunk_size=500,
        chunk_overlap=50
    )
    chunks = []
    chunk_sources = []
    # -----------------------------
    # Read PDFs
    # -----------------------------
    for uploaded_file in uploaded_files:
        file_text = ""
        reader = PdfReader(uploaded_file)
        for page in reader.pages:
            page_text = page.extract_text()
            if page_text:
                file_text += page_text + "\n"
        # Skip scanned PDFs
        if file_text.strip() == "":
            st.warning(f"No extractable text found in {uploaded_file.name}")
            continue
        file_chunks = text_splitter.split_text(file_text)
        for chunk in file_chunks:
            chunks.append(chunk)
            chunk_sources.append(uploaded_file.name)
    # -----------------------------
    # Check text
    # -----------------------------
    if len(chunks) == 0:
        st.error("No readable text found in uploaded PDFs.")
        st.stop()
    # -----------------------------
    # Embeddings
    # -----------------------------
    embedding_model = SentenceTransformer("all-MiniLM-L6-v2")
    embeddings = embedding_model.encode(chunks)
    embeddings = np.array(embeddings).astype("float32")
    # -----------------------------
    # FAISS
    # -----------------------------
    dimension = embeddings.shape[1]
    index = faiss.IndexFlatL2(dimension)
    index.add(embeddings)
    st.success("FAISS Index Created")
    st.write(f"📄 Total PDFs : {len(uploaded_files)}")
    st.write(f"📚 Total Chunks : {len(chunks)}")
    # -----------------------------
    # Question
    # -----------------------------
    question = st.text_input("Ask a question about the PDFs")
    if st.button("Get Answer"):
        if question.strip() == "":
            st.warning("Please enter a question.")
            st.stop()
        question_embedding = embedding_model.encode([question])
        question_embedding = np.array(question_embedding).astype("float32")
        distances, indices = index.search(question_embedding, 3)
        retrieved_chunks = []
        retrieved_sources = []
        for idx in indices[0]:
            retrieved_chunks.append(chunks[idx])
            retrieved_sources.append(chunk_sources[idx])
        context = "\n\n".join(retrieved_chunks)
        prompt = f"""
You are a helpful AI assistant.
Answer ONLY using the context below.
Context:
{context}
Question:
{question}
"""
        with st.spinner("Gemini is thinking..."):
            response = model.generate_content(prompt)
        st.success("Answer Generated!")
        st.subheader("Answer")
        st.write(response.text)
        st.subheader("Source Document")
        best_source = chunk_sources[indices[0][0]]
        st.write(f"📄 {best_source}")
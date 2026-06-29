# 📚 AI Knowledge Assistant

An AI-powered Knowledge Assistant that allows users to upload multiple PDF documents and ask questions based on their content using Retrieval-Augmented Generation (RAG).

## 🚀 Features

- 📄 Upload multiple PDF files
- 🔍 Semantic search using Sentence Transformers
- 🧠 FAISS Vector Database for fast retrieval
- 🤖 Gemini 2.5 Flash for answer generation
- 📌 Displays source document for every answer
- ⚡ Streamlit-based interactive UI

---

## 🛠️ Tech Stack

- Python
- Streamlit
- Google Gemini 2.5 Flash
- FAISS
- Sentence Transformers
- LangChain Text Splitter
- PyPDF

---

## 📂 Project Workflow

```text
Upload PDFs
      │
      ▼
Extract Text
      │
      ▼
Chunk Text
      │
      ▼
Generate Embeddings
      │
      ▼
Store in FAISS
      │
      ▼
User Question
      │
      ▼
Semantic Search
      │
      ▼
Gemini 2.5 Flash
      │
      ▼
Answer + Source Document
```

---

## 📸 Screenshots

## 📸 Screenshots

### 🏠 Home Page

![Home](images/home.png)

### 📄 PDF Upload

![Upload](images/upload.png)

### 🤖 AI Answer

![Answer](images/answer.png)

---

## ▶️ Installation

Clone the repository

```bash
git clone <repository-url>
```

Install dependencies

```bash
pip install -r requirements.txt
```

Create a `.env` file

```env
GEMINI_API_KEY=YOUR_API_KEY
```

Run the project

```bash
streamlit run app.py
```

---

## 💡 Future Improvements

- Chat History
- LangChain Integration
- FastAPI Backend
- React Frontend
- PostgreSQL + pgvector
- OCR support for scanned PDFs
- Conversation Memory

---

## 👩‍💻 Author

** Davuluri Yamini **

Aspiring AI Engineer | Python | GenAI | RAG | Machine Learning
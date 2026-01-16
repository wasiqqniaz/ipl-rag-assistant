# 🏏 IPL RAG Assistant

An end-to-end **Retrieval-Augmented Generation (RAG)** based question-answering system for IPL cricket data.  
This project allows users to ask natural language questions about IPL players, teams, roles, and captains using an interactive Streamlit UI backed by a FastAPI service.

---

## 🚀 Project Overview

The **IPL RAG Assistant** combines vector search and LLM reasoning to deliver accurate, context-aware answers strictly from the provided IPL documents.

Instead of guessing or hallucinating, the system retrieves relevant information from a vector database and generates answers only from verified context.

---

## 🎯 Purpose

- Enable **accurate IPL-related Q&A**
- Demonstrate **real-world RAG architecture**
- Showcase integration of **FastAPI + LangChain + Chroma + Streamlit**
- Prevent hallucinations using strict context grounding

---

## 🧠 RAG Workflow (High Level)

1. User asks a question via Streamlit UI
2. Query is sent to FastAPI backend
3. Relevant documents are retrieved from Chroma vector DB
4. Filters are dynamically applied using fuzzy matching (team, role)
5. Retrieved context is passed to Groq LLM
6. Answer is generated strictly from the context

---

## 🛠 Tech Stack

- **Frontend:** Streamlit
- **Backend API:** FastAPI
- **LLM:** Groq (LLaMA 3.3 – 70B)
- **Vector Database:** ChromaDB
- **Embeddings:** Sentence Transformers (MiniLM)
- **Framework:** LangChain
- **Environment Management:** python-dotenv

---

## ✨ Key Features

- 🔎 Semantic search using vector embeddings
- 🎯 Metadata-based filtering (Team, Role)
- 🧠 Fuzzy matching for misspelled team/role queries
- 🚫 Zero hallucination policy (context-only answers)
- ⚡ Fast API responses using Groq LLM
- 💬 Chat-style Streamlit interface
- ♻️ Persistent vector database

---

## 📊 Business Problem & Solution

### ❌ Problem

Traditional chatbots:

- Hallucinate answers
- Fail on misspellings
- Ignore structured metadata
- Provide inconsistent cricket information

### ✅ Solution

This RAG-based system:

- Retrieves **only relevant IPL documents**
- Applies **team & role filters**
- Uses **fuzzy matching** for user-friendly queries
- Generates **fact-grounded answers only**

---

## 📈 Business Impact & Insights

- Improves answer accuracy and trust
- Reduces misinformation risk
- Demonstrates scalable RAG architecture
- Easily extendable to full IPL datasets
- Suitable for sports analytics & fan engagement platforms

---

## Repo Structure

├── app.py
├── streamlit_app.py
├── rag_workflow.py
├── documents.py
├── requirements.txt
├── .env
├── .gitignore
├── my_chroma_db/

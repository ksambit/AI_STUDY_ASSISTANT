# 📚 AI Study Assistant

> **Privacy-First, Fully Local RAG Platform for Academic Document Intelligence**

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Python 3.10+](https://img.shields.io/badge/Python-3.10%2B-3776AB?logo=python&logoColor=white)](https://www.python.org/)
[![Streamlit](https://img.shields.io/badge/Streamlit-1.30%2B-FF4B4B?logo=streamlit&logoColor=white)](https://streamlit.io/)
[![LangChain](https://img.shields.io/badge/LangChain-Integrated-121212?logo=chainlink&logoColor=white)](https://www.langchain.com/)
[![Ollama](https://img.shields.io/badge/Ollama-Local_AI-000000?logo=ollama&logoColor=white)](https://ollama.ai/)
[![ChromaDB](https://img.shields.io/badge/ChromaDB-Vector_Store-FF6600)](https://www.trychroma.com/)

**AI Study Assistant** is a local, privacy-centric application that turns academic PDFs into interactive study tools. Built on Retrieval-Augmented Generation (RAG), it runs local embeddings and LLMs using Ollama—keeping your data entirely offline without cloud API costs or privacy risks.

---

## ⚡ Key Features

* **📄 Multi-PDF Processing:** Upload and analyze multiple documents simultaneously.
* **🔍 Precision RAG Q&A:** Ask questions and receive contextual answers with exact page citations.
* **📝 Automated Summarization:** Generate per-document and multi-document consolidated summaries.
* **🎴 Flashcard & Notes Generator:** Convert complex readings into structured study notes and flashcards.
* **🎓 Exam Paper Generator:** Automatically generate university-style exam practice papers.
* **💾 Export Capabilities:** Download summaries, notes, and flashcards directly.
* **🔒 100% Private & Offline:** Zero external API calls; powered by local vector search and LLMs.

---

## 🛠️ Tech Stack

| Domain | Technology | Description |
| :--- | :--- | :--- |
| **Frontend & UI** | [Streamlit](https://streamlit.io/) | Interactive web interface & state management |
| **Framework** | [LangChain](https://www.langchain.com/) | RAG orchestration & document loaders |
| **Vector Database** | [ChromaDB](https://www.trychroma.com/) | High-performance local vector storage |
| **Embeddings** | `mxbai-embed-large` | Local dense vector embeddings via Ollama |
| **LLM** | `Llama 3.2` | Local inference model running via Ollama |
| **Document Processing**| `PyPDFLoader` | Structured extraction of PDF texts and metadata |

---

## 🏗️ System Architecture

```mermaid
flowchart TD
    subgraph Data Preparation
        A[PDF Documents] --> B[PyPDFLoader]
        B --> C[RecursiveCharacterTextSplitter]
        C --> D[mxbai-embed-large]
        D --> E[(ChromaDB Vector Store)]
    end

    subgraph RAG Pipeline & Inference
        F[User Query / Prompt] --> G[Similarity Search]
        E --> G
        G --> H[Context + Prompt Template]
        H --> I[Llama 3.2 via ChatOllama]
        I --> J[Streamlit UI Display]
    end

```

---

# 📸 Screenshots

A quick look at the AI Study Assistant interface and its core features.

| 🏠 Home Page | 📄 Multiple PDF Upload |
|--------------|------------------------|
| ![](assets/home.png) | ![](assets/multiple_upload.png) |

| ✅ Upload Success | 💬 Question Answering |
|-------------------|-----------------------|
| ![](assets/upload_success.png) | ![](assets/question_answer.png) |

| 📖 PDF Summary | 📚 Study Notes |
|----------------|----------------|
| ![](assets/summary.png) | ![](assets/study_notes.png) |

| 🎴 Flashcards | 🎓 Exam Paper Generator |
|---------------|-------------------------|
| ![](assets/flashcards.png) | ![](assets/exam_paper.png) |

---
```

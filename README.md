
# Local Enterprise Knowledge Assistant with Web Interface

A Retrieval-Augmented Generation (RAG) application that enables users to query enterprise documents through a ChatGPT-style web interface.

The system generates embeddings using Sentence Transformers, stores them in a FAISS vector database, retrieves relevant document chunks, and generates grounded answers using a locally hosted Qwen3 model through Ollama.

---

# Features

* ChatGPT-style web interface
* Local Retrieval-Augmented Generation (RAG)
* Enterprise document search
* Semantic search with FAISS
* Sentence Transformer embeddings
* Local LLM inference with Ollama
* FastAPI backend
* Next.js frontend

---

# System Architecture

```text
Enterprise Documents
        │
        ▼
Chunk Documents
        │
        ▼
Generate Embeddings
        │
        ▼
Build FAISS Index
        │
        ▼
────────────────────────────
        │
        ▼
User Question
        │
        ▼
Generate Query Embedding
        │
        ▼
Search FAISS
        │
        ▼
Retrieve Relevant Chunks
        │
        ▼
Send Context to Qwen3
        │
        ▼
Generate Answer
        │
        ▼
Display in Next.js Chat Interface
```

---

# Tech Stack

## Backend

* Python 3.10
* FastAPI
* Uvicorn
* FAISS
* Sentence Transformers
* Ollama

## Frontend

* Next.js
* React
* TypeScript
* Tailwind CSS

## Models

### Embedding Model

```
BAAI/bge-base-en-v1.5
```

### Language Model

```
qwen3:4b
```

---

# Project Structure

```text
Local-Enterprise-Knowledge-Assistant/
│
├── backend/
│   ├── main.py
│   │   FastAPI application.
│   │
│   ├── rag.py
│   │   RAG pipeline.
│   │
│   ├── chunk_batch.pkl
│   │   Document chunks.
│   │
│   ├── embeddings.npy
│   │   Document embeddings.
│   │
│   ├── faiss_index.bin
│   │   FAISS vector index.
│   │
│   └── __pycache__/
│       Python cache files.
│
├── frontend/
│   ├── app/
│   │   Next.js application.
│   │
│   ├── public/
│   │   Static assets.
│   │
│   ├── node_modules/
│   │   Installed npm packages.
│   │
│   ├── package.json
│   │   Project dependencies and scripts.
│   │
│   ├── package-lock.json
│   │   Locked dependency versions.
│   │
│   ├── tsconfig.json
│   │   TypeScript configuration.
│   │
│   ├── next.config.ts
│   │   Next.js configuration.
│   │
│   ├── next-env.d.ts
│   │   Next.js TypeScript definitions.
│   │
│   ├── eslint.config.mjs
│   │   ESLint configuration.
│   │
│   ├── postcss.config.mjs
│   │   PostCSS configuration.
│   │
│   ├── README.md
│   │   Frontend documentation.
│   │
│   ├── AGENTS.md
│   │   AI agent instructions.
│   │
│   └── CLAUDE.md
│       Claude Code instructions.
│
├── notebook/
│   └── Local_Enterprise_Knowledge_Assistant_Prototype.ipynb
│       Development notebook.
│
├── chunk_batch.pkl
│   Backup document chunks.
│
├── embeddings.npy
│   Backup document embeddings.
│
├── faiss_index.bin
│   Backup FAISS index.
│
├── requirements.txt
│   Python dependencies.
│
└── README.md
    Project documentation.
```

---

# Installation

Clone the repository.

```bash
git clone https://github.com/<your-username>/Local-Enterprise-Knowledge-Assistant.git

cd Local-Enterprise-Knowledge-Assistant
```

Create a virtual environment.

### Windows

```bash
python -m venv .venv

.venv\Scripts\activate
```

### macOS / Linux

```bash
python3 -m venv .venv

source .venv/bin/activate
```

Install the dependencies.

```bash
pip install -r requirements.txt
```

---

# Install Ollama

Install Ollama.

https://ollama.com

Download the model.

```bash
ollama pull qwen3:4b
```

or

```bash
ollama pull llama3.2:3b
```

Start Ollama.

```bash
ollama serve
```

---

# Run the Backend

```bash
cd backend

uvicorn main:app --reload
```

Backend API

```
http://localhost:8000
```

---

# Run the Frontend

```bash
cd frontend

npm install

npm run dev
```

Frontend

```
http://localhost:3000
```

---

# Workflow

1. Load enterprise documents.
2. Split documents into chunks.
3. Generate document embeddings.
4. Build the FAISS index.
5. Receive a user question.
6. Generate the query embedding.
7. Search the FAISS index.
8. Retrieve relevant document chunks.
9. Generate an answer with Qwen3.
10. Display the answer in the web interface.

---

# Future Improvements

* Conversation memory
* User authentication
* Docker deployment
* AWS Bedrock integration
* Pinecone vector database

---

# License

# License

This project is licensed under the MIT License. See the [LICENSE](LICENSE) file for details.

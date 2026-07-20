# Local Enterprise Knowledge Assistant

A Retrieval-Augmented Generation (RAG) app for querying enterprise documents through a
ChatGPT-style web interface — entirely local, with no external API calls.

Documents are chunked and embedded with Sentence Transformers, indexed in FAISS, and
retrieved chunks are passed as context to a locally hosted Qwen3 model via Ollama to
generate grounded answers.

## Features

- ChatGPT-style web interface
- Local Retrieval-Augmented Generation (RAG)
- Semantic search over enterprise documents with FAISS
- Local LLM inference via Ollama (no external API calls)
- FastAPI backend, Next.js frontend

## Architecture

**Indexing (offline):**

```
Enterprise Documents → Chunk → Embed → Build FAISS Index
```

**Query (online):**

```
User Question → Embed Query → Search FAISS → Retrieve Chunks
              → Send Context to Qwen3 → Generate Answer → Display in Chat UI
```

## Tech Stack

| Layer | Stack |
|---|---|
| Backend | Python 3.10, FastAPI, Uvicorn, FAISS, Sentence Transformers, Ollama |
| Frontend | Next.js, React, TypeScript, Tailwind CSS |
| Embedding model | `BAAI/bge-base-en-v1.5` |
| Language model | `qwen3:4b` |

## Project Structure

```
Local-Enterprise-Knowledge-Assistant/
├── backend/
│   ├── main.py             # FastAPI application
│   ├── rag.py               # RAG pipeline
│   ├── chunk_batch.pkl      # Document chunks
│   ├── embeddings.npy       # Document embeddings
│   └── faiss_index.bin      # FAISS vector index
├── frontend/
│   ├── app/                 # Next.js application
│   └── public/              # Static assets
├── notebook/
│   └── Local_Enterprise_Knowledge_Assistant_Prototype.ipynb
└── requirements.txt
```

## Setup

### 1. Clone and install backend dependencies

```bash
git clone https://github.com/YukPingLee/Local-Enterprise-Knowledge-Assistant-with-Web-Interface-Prototype-.git
cd Local-Enterprise-Knowledge-Assistant-with-Web-Interface-Prototype-

python3 -m venv .venv
source .venv/bin/activate      # Windows: .venv\Scripts\activate

pip install -r requirements.txt
```

### 2. Install Ollama and pull a model

Install from [ollama.com](https://ollama.com), then:

```bash
ollama pull qwen3:4b     # or: ollama pull llama3.2:3b
ollama serve
```

### 3. Run the backend

```bash
cd backend
uvicorn main:app --reload
```

Serves the API at `http://localhost:8000`.

### 4. Run the frontend

```bash
cd frontend
npm install
npm run dev
```

Open `http://localhost:3000`.

## Workflow

1. Load and chunk enterprise documents.
2. Generate document embeddings and build the FAISS index.
3. On each user question, embed the query and search the FAISS index.
4. Retrieve the most relevant chunks and send them as context to Qwen3.
5. Generate and display the grounded answer in the web interface.

## Future Improvements

- Conversation memory
- User authentication
- Docker deployment
- AWS Bedrock integration
- Pinecone vector database

## License

This project is licensed under the MIT License.

# Enterprise AI Operating System (AIOS) — Project Analysis

> **Generated:** 2026-06-08  
> **Project Root:** `C:\Users\sagar\OneDrive\Desktop\Enterprise-AI-Operating-System`

---

## 1. Overview

**Enterprise AI Operating System (AIOS)** is an API-first backend platform designed for enterprise AI workloads. It enables document ingestion, semantic search via vector databases, and natural language chat powered by large language models (LLMs) using Retrieval-Augmented Generation (RAG).

**Objective:** Allow users to upload documents, build a knowledge base, and interact with organizational knowledge using natural language — all exposed through FastAPI endpoints and Swagger documentation.

**Status:** MVP (Phase 1) — core structure is scaffolded; some endpoints are partially implemented.

---

## 2. Project Structure

```
Enterprise-AI-Operating-System/
├── backend/                          # Main application
│   ├── app/
│   │   ├── api/
│   │   │   └── endpoints/
│   │   │       ├── chat.py           # Chat history endpoint
│   │   │       └── documents.py      # Document listing endpoint
│   │   ├── database/
│   │   │   ├── qdrant.py             # Qdrant vector DB client & init
│   │   │   └── session.py            # SQLAlchemy PostgreSQL session
│   │   ├── models/
│   │   │   ├── chat.py               # ChatHistory ORM model
│   │   │   └── document.py           # Document ORM model
│   │   ├── rag/
│   │   │   ├── embeddings.py         # OpenAI embedding generation
│   │   │   └── llm.py                # OpenAI LLM answer generation
│   │   ├── schemas/
│   │   │   ├── chat.py               # Chat request/response Pydantic models
│   │   │   └── document.py           # Document Pydantic models
│   │   ├── services/                 # (empty) — intended service layer
│   │   ├── utils/                    # (empty) — intended utilities
│   │   └── main.py                   # FastAPI app entry point
│   ├── venv/                         # Python virtual environment
│   ├── .env.example                  # Environment variable template
│   ├── docker-compose.yml            # PostgreSQL & Qdrant services
│   └── requirements.txt              # Python dependencies
├── menv/                             # (alternate virtual environment)
├── flow.txt                          # Project specification document
├── .git/                             # Git repository (no commits yet)
└── PROJECT_ANALYSIS.md               # This file
```

---

## 3. Technology Stack

| Layer               | Technology                           | Version / Notes              |
|---------------------|--------------------------------------|------------------------------|
| **Language**        | Python                               | 3.12+                        |
| **Web Framework**   | FastAPI                              | 0.109.2                      |
| **ASGI Server**     | Uvicorn                              | 0.27.1                       |
| **ORM**             | SQLAlchemy                           | 2.0.25                       |
| **Database**        | PostgreSQL 15                        | via psycopg[binary]          |
| **Vector DB**       | Qdrant                               | client 1.7.3                 |
| **LLM**             | OpenAI GPT-4o                        | via openai 1.12.0            |
| **Embeddings**      | OpenAI text-embedding-ada-002        | 1536 dimensions              |
| **Validation**      | Pydantic                             | 2.6.1                        |
| **PDF Processing**  | PyPDF                                | 4.0.1                        |
| **Text Splitting**  | LangChain text splitters             | 0.0.1                        |
| **Containerization**| Docker / docker-compose              | PostgreSQL + Qdrant services |
| **Config Mgmt**     | python-dotenv                        | 1.0.1                        |

---

## 4. Architecture & Data Flow

### 4.1 Document Ingestion Pipeline (planned)

```
PDF Upload → Text Extraction → Chunking → Embedding Generation → Qdrant Storage
```

- `POST /upload-document` accepts a PDF file.
- PyPDF extracts raw text.
- LangChain text splitters break text into chunks.
- OpenAI embeddings (`text-embedding-ada-002`) convert chunks into 1536-dimensional vectors.
- Vectors + metadata are stored in the `aios_documents` Qdrant collection.

### 4.2 RAG Chat Pipeline (partially implemented)

```
Question → Embedding → Similarity Search (Qdrant) → Context Retrieval → GPT-4o → Answer + Sources
```

- `POST /chat` accepts a user question.
- Question is embedded using OpenAI.
- Qdrant performs cosine similarity search to retrieve relevant document chunks.
- Retrieved context is passed to GPT-4o with a grounded system prompt.
- Answer is returned along with source citations.

### 4.3 Supporting Flows

- `GET /chat/history` — retrieves all past interactions from PostgreSQL.
- `GET /documents/` — lists uploaded document metadata.

---

## 5. Database Schema

### 5.1 PostgreSQL — `chat_history` table (`models/chat.py`)

| Column    | Type     | Notes                              |
|-----------|----------|-------------------------------------|
| id        | String   | Primary key, auto-generated UUID    |
| question  | Text     | User's question                     |
| answer    | Text     | AI-generated answer                 |
| timestamp | DateTime | Default: `datetime.utcnow`          |

### 5.2 PostgreSQL — `documents` table (`models/document.py`)

| Column          | Type     | Notes                              |
|-----------------|----------|-------------------------------------|
| id              | String   | Primary key, auto-generated UUID    |
| name            | String   | Document filename                   |
| upload_timestamp| DateTime | Default: `datetime.utcnow`          |

### 5.3 Qdrant — `aios_documents` collection (`database/qdrant.py`)

| Parameter       | Value                            |
|-----------------|----------------------------------|
| Collection Name | `aios_documents`                 |
| Vector Size     | 1536                             |
| Distance Metric | Cosine                           |
| Vectors         | OpenAI text-embedding-ada-002    |

---

## 6. API Endpoints

| Method | Path              | Description                  | Status      |
|--------|-------------------|------------------------------|-------------|
| GET    | `/`               | Root health check            | Implemented |
| GET    | `/documents/`     | List all uploaded documents  | Implemented |
| GET    | `/chat/history`   | Retrieve chat history        | Implemented |
| POST   | `/upload-document`| Upload a PDF document        | **Missing** |
| POST   | `/chat`           | Ask a question (RAG)         | **Missing** |

### 6.1 Planned Schemas (from `schemas/`)

**ChatRequest:**
```json
{ "question": "What is the leave policy?" }
```

**ChatResponse:**
```json
{
  "answer": "...",
  "sources": [
    { "document_name": "...", "page": 1, "text": "..." }
  ]
}
```

**DocumentResponse:**
```json
{
  "id": "uuid",
  "name": "filename.pdf",
  "upload_timestamp": "2026-06-08T12:00:00"
}
```

---

## 7. Key Files — Analysis

### 7.1 `main.py` — Application Entry Point
- Initializes SQLAlchemy models (`Base.metadata.create_all`).
- Initializes Qdrant collection (`init_qdrant()`).
- Mounts routers: `/documents` and `/chat`.
- Serves root health-check endpoint.
- Uvicorn runs on `0.0.0.0:8000` with hot reload.

### 7.2 `database/session.py` — SQLAlchemy Engine
- Reads `DATABASE_URL` from environment.
- Creates engine, session factory, and declarative `Base`.
- Provides `get_db()` dependency for FastAPI.

### 7.3 `database/qdrant.py` — Qdrant Client
- Reads `QDRANT_HOST`, `QDRANT_PORT`, `QDRANT_API_KEY` from environment.
- `get_qdrant_client()` returns a configured Qdrant client.
- `init_qdrant()` creates the `aios_documents` collection if it doesn't exist.

### 7.4 `rag/embeddings.py` — OpenAI Embeddings
- Loads `OPENAI_API_KEY` from environment.
- `get_embedding(text)` returns a 1536-dim float vector.

### 7.5 `rag/llm.py` — GPT-4o Answer Generation
- `generate_answer(question, context)` sends a grounded prompt to GPT-4o.
- Uses `temperature=0.0` for deterministic output.
- Falls back to: *"I do not have information regarding this based on the provided documents."*

### 7.6 `api/endpoints/chat.py` — Chat History
- `GET /chat/history` returns all `ChatHistory` records ordered by timestamp ascending.

### 7.7 `api/endpoints/documents.py` — Document Listing
- `GET /documents/` returns all `Document` records ordered by upload timestamp descending.

---

## 8. Infrastructure

### 8.1 Docker Compose (`docker-compose.yml`)

Two services:
- **PostgreSQL 15** — `aios_postgres` container on port `5432`, persisted via `postgres_data` volume.
- **Qdrant** — latest image on ports `6333` (gRPC) and `6334` (HTTP), persisted via `qdrant_data` volume.

### 8.2 Environment Variables (`.env.example`)

| Variable         | Default Value                                              |
|------------------|------------------------------------------------------------|
| `DATABASE_URL`   | `postgresql://aios_user:aios_password@localhost:5432/aios_db` |
| `QDRANT_HOST`    | `localhost`                                                |
| `QDRANT_PORT`    | `6333`                                                     |
| `QDRANT_API_KEY` | *(empty)*                                                  |
| `OPENAI_API_KEY` | *(required)*                                               |

---

## 9. Implementation Gaps & Recommendations

| Gap | Details | Recommendation |
|-----|---------|---------------|
| **Missing endpoints** | `POST /upload-document` and `POST /chat` are defined in `flow.txt` but not implemented | Implement document upload with PDF parsing, chunking, embedding, and Qdrant insertion; implement chat endpoint with embedding search + LLM generation |
| **Empty directories** | `services/` and `utils/` exist but contain no files | Add service-layer modules for document processing and RAG orchestration following clean architecture |
| **Missing `__init__.py`** | `app/` subpackages lack `__init__.py` files | Add `__init__.py` (or use `namespace packages` in Python 3.12+) |
| **No error handling** | Endpoints lack try/except blocks and logging | Add proper exception handling, HTTP status codes, and structured logging |
| **No authentication** | No auth middleware or API key validation | Add API key or JWT-based authentication for production readiness |
| **No tests** | No test directory or test files | Add unit/integration tests with pytest |
| **No README** | Missing setup/run instructions | Create README.md with Docker setup, environment config, and API usage |

---

## 10. Dependency Map

```
requirements.txt
├── fastapi              → Web framework
├── uvicorn              → ASGI server
├── sqlalchemy           → ORM
├── psycopg[binary]      → PostgreSQL driver
├── qdrant-client        → Vector DB client
├── openai               → LLM & Embeddings API
├── pypdf                → PDF text extraction
├── python-dotenv        → Environment config
├── pydantic             → Request/response validation
├── langchain-text-splitters → Document chunking
└── python-multipart     → File upload support
```

---

## 11. Git Status

- **Branch:** `main`
- **Commits:** 0 (no commits yet)
- **Repository:** Initialized but empty.

---

## 12. Quick Start

```bash
# 1. Start infrastructure
docker-compose up -d

# 2. Create .env from template
cp .env.example .env
# Edit .env → set OPENAI_API_KEY

# 3. Activate virtual environment
.\venv\Scripts\Activate.ps1

# 4. Install dependencies
pip install -r requirements.txt

# 5. Run the server
uvicorn app.main:app --reload

# 6. Open Swagger UI
# http://localhost:8000/docs
```

---

## 13. Summary

**AIOS** is a well-structured MVP scaffold for an enterprise RAG platform. The architecture follows clean separation of concerns (models, schemas, database, RAG, API endpoints). Integration points for PostgreSQL, Qdrant, and OpenAI are configured. The two critical endpoints (`POST /upload-document` and `POST /chat`) and supporting service/util layers are not yet implemented. With those additions plus error handling, auth, and tests, this project would be production-ready.

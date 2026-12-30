# HiWatch-Rag

### A Google Drive-powered Retrieval-Augmented Generation (RAG) System

HiWatch-Rag is a document-based question-answering system that connects to Google Drive, processes documents, stores their vector embeddings, and uses a Large Language Model (LLM) to generate context-aware answers.

The system follows a Retrieval-Augmented Generation (RAG) architecture, allowing users to ask natural-language questions and receive answers grounded in information retrieved from their documents.

### Problem Statement

Organizations store large amounts of information across PDFs, Google Docs, and text files. Finding specific information across these documents manually can be time-consuming.

HiWatch-Rag aims to simplify this process by:

- Connecting to a specified Google Drive folder.
- Extracting and processing documents automatically.
- Splitting documents into meaningful chunks.
- Generating vector embeddings for semantic representation.
- Retrieving relevant information based on user queries.
- Using an LLM to generate answers grounded in retrieved document content.
## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Google Drive API | Fetching documents from Google Drive |
| Google OAuth 2.0 | Secure Google Drive authentication |
| PyPDF | Extracting text from PDF documents |
| SentenceTransformers | Generating document and query embeddings |
| all-MiniLM-L6-v2 | Pre-trained embedding model |
| FAISS | Vector storage and similarity search |
| Google Gemini API | Generating answers using retrieved context |
| python-dotenv | Managing environment variables |

### Why These Technologies?

- **SentenceTransformers:** Converts text into dense numerical vectors that capture semantic meaning, enabling similarity-based retrieval.
- **all-MiniLM-L6-v2:** A lightweight embedding model that produces 384-dimensional vectors, making it suitable for efficient semantic search.
- **FAISS:** Provides efficient similarity search over stored embeddings without requiring a separate vector database server.
- **Google Gemini:** Generates natural-language answers using relevant document chunks retrieved by the RAG pipeline.
- **Google Drive API:** Allows the system to work with documents stored in a user-specified Drive folder rather than relying on manually uploaded files.

### Core Architecture

The project follows a Retrieval-Augmented Generation (RAG) architecture:

1. **Document ingestion:** Fetch supported documents from Google Drive.
2. **Text extraction:** Extract readable content from PDFs, Google Docs, and TXT files.
3. **Preprocessing:** Clean extracted text and divide it into overlapping chunks.
4. **Embedding generation:** Convert chunks into numerical vectors using SentenceTransformers.
5. **Vector storage:** Store embeddings and associated metadata using FAISS.
6. **Retrieval:** Convert user queries into embeddings and retrieve the most relevant chunks.
7. **Answer generation:** Pass retrieved context to Gemini to generate grounded answers.
## Project Structure

```text
HiWatch-Rag/
│
├── app/
│   ├── api/
│   │
│   ├── connectors/
│   │   └── google_drive.py
│   │
│   ├── processing/
│   │   ├── extract.py
│   │   ├── clean.py
│   │   ├── chunk.py
│   │   └── ingest.py
│   │
│   ├── embeddings/
│   │   └── embed.py
│   │
│   ├── vector_store/
│   │   └── store.py
│   │
│   ├── search/
│   │   └── search.py
│   │
│   ├── rag/
│   │   └── generator.py
│   │
│   └── main.py
│
├── tests/
│   ├── test_google_drive.py
│   ├── test_extract.py
│   ├── test_clean.py
│   ├── test_chunk.py
│   ├── test_embeddings.py
│   ├── test_vector_store.py
│   ├── test_search.py
│   ├── test_ingest.py
│   ├── test_gemini.py
│   └── inspect_chunks.py
│
├── vector_store/          # Generated FAISS data (ignored by Git)
│
├── data/
├── .env                   # Environment variables (not committed)
├── .gitignore
├── requirements.txt
├── Dockerfile
└── README.md
```

### Module Responsibilities

| Module | Responsibility |
|---|---|
| `connectors/` | Google Drive authentication and document discovery |
| `processing/extract.py` | Extract text from supported document formats |
| `processing/clean.py` | Normalize and clean extracted text |
| `processing/chunk.py` | Split documents into overlapping chunks |
| `processing/ingest.py` | Coordinate the document ingestion pipeline |
| `embeddings/` | Generate vector embeddings |
| `vector_store/` | Build, save, and load the FAISS index |
| `search/` | Perform semantic similarity search |
| `rag/` | Generate answers using Gemini |
| `tests/` | Test individual components and the integrated pipeline |
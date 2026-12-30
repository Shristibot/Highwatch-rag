# HiWatch-Rag

### A Google Drive-Powered Retrieval-Augmented Generation (RAG) System

HiWatch-Rag is a document-based question-answering system that connects to Google Drive, processes documents, stores their vector embeddings, and uses a Large Language Model (LLM) to generate context-aware answers.

The system follows a Retrieval-Augmented Generation (RAG) architecture, allowing users to ask natural-language questions and receive answers grounded in information retrieved from their documents.

It also supports document metadata extraction and version-aware retrieval, helping prioritize the latest effective policy when multiple versions of the same document exist.

## Problem Statement

Organizations store large amounts of information across PDFs, Google Docs, and text files. Finding specific information across these documents manually can be time-consuming.

HiWatch-Rag aims to simplify this process by:

- Connecting to a specified Google Drive folder.
- Extracting and processing documents automatically.
- Cleaning and splitting documents into smaller, overlapping chunks.
- Generating vector embeddings for semantic representation.
- Storing embeddings and document metadata using FAISS.
- Retrieving relevant information based on user queries.
- Identifying document versions using metadata such as policy code, version, and effective date.
- Using an LLM to generate answers grounded in retrieved document content.
- Exposing ingestion and question-answering functionality through FastAPI endpoints.

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| FastAPI | REST API development |
| Google Drive API | Fetching documents from Google Drive |
| Google OAuth 2.0 | Google Drive authentication |
| PyPDF | Extracting text from PDF documents |
| SentenceTransformers | Generating document and query embeddings |
| all-MiniLM-L6-v2 | Pre-trained embedding model |
| FAISS | Vector storage and similarity search |
| Google Gemini API | Generating answers using retrieved context |
| Pydantic | API request validation |
| python-dotenv | Managing environment variables |

### Why These Technologies?

- **SentenceTransformers:** Converts text into dense numerical vectors that capture semantic meaning, enabling similarity-based retrieval.
- **all-MiniLM-L6-v2:** A lightweight embedding model that produces 384-dimensional vectors, making it suitable for efficient semantic search.
- **FAISS:** Provides efficient similarity search over stored embeddings without requiring a separate vector database server.
- **Google Gemini:** Generates natural-language answers using relevant document chunks retrieved by the RAG pipeline.
- **Google Drive API:** Allows the system to work with documents stored in a user-specified Drive folder.
- **FastAPI:** Exposes the document retrieval and question-answering pipeline through REST API endpoints.

## Core Architecture

The project follows a Retrieval-Augmented Generation (RAG) architecture.

### Document Ingestion Pipeline

1. **Document discovery:** Fetch supported documents from Google Drive.
2. **Text extraction:** Extract readable content from PDFs, Google Docs, and TXT files.
3. **Preprocessing:** Clean and normalize extracted text.
4. **Metadata extraction:** Identify document metadata such as policy code, version, and effective date.
5. **Document chunking:** Divide documents into smaller overlapping chunks.
6. **Embedding generation:** Convert chunks into numerical vectors using SentenceTransformers.
7. **Vector storage:** Store embeddings and associated metadata using FAISS.

### Question Answering Pipeline

1. **User query:** Accept a natural-language question through the FastAPI endpoint.
2. **Query embedding:** Convert the question into a vector using the same embedding model.
3. **Semantic retrieval:** Retrieve relevant document chunks using FAISS similarity search.
4. **Document deduplication:** Retain the highest-scoring chunk per document.
5. **Version-aware ranking:** For latest-policy queries, identify policy versions and prioritize the most recently effective version.
6. **Context construction:** Prepare retrieved document content and metadata.
7. **Answer generation:** Send the question and retrieved context to Gemini.
8. **Response generation:** Return the generated answer, source filenames, and retrieved source metadata.

### Architecture Diagram

```text
                  Google Drive
                       |
                       v
              Document Discovery
                       |
                       v
                Text Extraction
                       |
                       v
                 Text Cleaning
                       |
                       v
              Metadata Extraction
                       |
                       v
               Document Chunking
                       |
                       v
             Embedding Generation
                       |
                       v
                  FAISS Index
                       |
                       |
                       |
User Query ------------+
      |
      v
Query Embedding
      |
      v
Semantic Retrieval
      |
      v
 Document Deduplication
      |
      v
Version-Aware Ranking
      |
      v
Relevant Document Chunks
      |
      v
  Context Construction
      |
      v
      Gemini LLM
      |
      v
  Generated Answer
      |
      v
Answer + Sources + Metadata
```

## Project Structure

```text
HiWatch-Rag/
│
├── app/
│   ├── api/
│   │   ├── __init__.py
│   │   ├── query.py
│   │   └── sync.py
│   │
│   ├── connectors/
│   │   ├── __init__.py
│   │   └── google_drive.py
│   │
│   ├── processing/
│   │   ├── __init__.py
│   │   ├── extract.py
│   │   ├── clean.py
│   │   ├── chunk.py
│   │   ├── structured_chunk.py
│   │   ├── document_metadata.py
│   │   └── ingest.py
│   │
│   ├── embeddings/
│   │   ├── __init__.py
│   │   └── embed.py
│   │
│   ├── vector_store/
│   │   ├── __init__.py
│   │   └── store.py
│   │
│   ├── search/
│   │   ├── __init__.py
│   │   └── search.py
│   │
│   ├── rag/
│   │   ├── __init__.py
│   │   └── generator.py
│   │
│   ├── __init__.py
│   └── main.py
│
├── tests/
│   ├── evaluation_dataset.json
│   ├── evaluate_retrieval.py
│   ├── compare_chunking.py
│   ├── inspect_chunks.py
│   ├── inspect_index_metadata.py
│   ├── inspect_policy_metadata.py
│   ├── diagnose_document.py
│   ├── test_drive.py
│   ├── test_extract.py
│   ├── test_ingest.py
│   ├── test_document_metadata.py
│   └── test_version_ranking.py
│
├── vector_store/              # Generated FAISS index and metadata
├── data/                      # Local data directory
├── .env                       # Environment variables (not committed)
├── .gitignore
├── requirements.txt
├── Dockerfile
└── README.md
```

## Module Responsibilities

| Module | Responsibility |
|---|---|
| `connectors/google_drive.py` | Google Drive authentication and document discovery |
| `processing/extract.py` | Extract text from supported document formats |
| `processing/clean.py` | Normalize and clean extracted text |
| `processing/chunk.py` | Split documents into overlapping chunks |
| `processing/structured_chunk.py` | Experimental structure-aware chunking |
| `processing/document_metadata.py` | Extract policy code, version, and effective date |
| `processing/ingest.py` | Coordinate the document ingestion pipeline |
| `embeddings/embed.py` | Generate vector embeddings |
| `vector_store/store.py` | Build, save, and load the FAISS index and metadata |
| `search/search.py` | Perform semantic retrieval and version-aware ranking |
| `rag/generator.py` | Generate grounded answers using Gemini |
| `api/sync.py` | Expose document synchronization functionality |
| `api/query.py` | Handle question-answering requests |
| `main.py` | Initialize the FastAPI application and register routers |
| `tests/` | Evaluate retrieval, chunking, metadata extraction, and version ranking |

## Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/Shristibot/Highwatch-rag.git
cd Highwatch-rag
```

### 2. Create a Virtual Environment

For macOS/Linux:

```bash
python3 -m venv venv
source venv/bin/activate
```

### 3. Install Dependencies

```bash
python -m pip install -r requirements.txt
```

### 4. Configure Google Drive API

The application uses Google OAuth 2.0 to access documents stored in Google Drive.

1. Open the [Google Cloud Console](https://console.cloud.google.com/).
2. Create or select a Google Cloud project.
3. Enable the Google Drive API.
4. Configure the OAuth consent screen.
5. Create an OAuth client ID with the Desktop App application type.
6. Download the OAuth client credentials JSON file.
7. Rename the downloaded file to `credentials.json`.
8. Place it in the project root directory.

On the first authenticated request, the application opens a browser for Google sign-in and authorization. The resulting OAuth token is stored locally in `token.json`.

### 5. Configure Gemini API

1. Visit [Google AI Studio](https://aistudio.google.com/api-keys).
2. Generate a Gemini API key.
3. Create a `.env` file in the project root.

Add the following:

```env
GEMINI_API_KEY=your_gemini_api_key
```

Replace the placeholder with your actual API key.

**Important:** Never commit `.env`, `credentials.json`, or `token.json` to GitHub.

### 6. Configure the Google Drive Folder

Create a folder in Google Drive containing the documents you want to index.

Copy its folder ID from the Google Drive URL.

Pass this folder ID to the ingestion function:

```python
from app.processing.ingest import ingest_drive_folder

folder_id = "YOUR_GOOGLE_DRIVE_FOLDER_ID"

result = ingest_drive_folder(folder_id)

print(result)
```

The ingestion pipeline discovers supported documents inside the specified folder and processes them for indexing.

The folder ID is supplied dynamically, allowing the pipeline to work with different document collections.

## Running the Application

### 1. Ingest Documents

Run the ingestion pipeline using the configured Google Drive folder ID.

```bash
python -m tests.test_ingest
```

This processes the available documents, generates embeddings, and saves the FAISS index and document metadata.

### 2. Start the FastAPI Server

```bash
uvicorn app.main:app --reload
```

The API will be available at:

`http://127.0.0.1:8000`

### 3. Open Interactive API Documentation

Visit:

`http://127.0.0.1:8000/docs`

FastAPI provides an interactive Swagger UI where the available endpoints can be tested.

### Available API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | API welcome message |
| GET | `/health` | Health check |
| POST | `/ask` | Ask questions about indexed documents |
| POST | `/sync-drive` | Synchronize documents from Google Drive |

### Example Question Request

**Endpoint:** `POST /ask`

Request:

```json
{
    "question": "What is the refund window under the latest refund policy?",
    "top_k": 3
}
```

Example response:

```json
{
    "question": "What is the refund window under the latest refund policy?",
    "answer": "Based on the most recently effective version of the refund policy (Version 2.0, effective April 1, 2026), the refund window is within 14 days of delivery.",
    "sources": [
        "Refund_Policy.pdf",
        "Refund_Policy_2024.pdf",
        "Supplier_Email.txt"
    ],
    "retrieved_chunks": 3,
    "source_details": [
        {
            "file_name": "Refund_Policy.pdf",
            "policy_code": "POL-REF-002",
            "version": "2.0",
            "effective_date": "2026-04-01",
            "similarity_score": 0.4818
        }
    ]
}
```

The response includes the generated answer, source filenames, number of retrieved chunks, and metadata associated with retrieved documents.

*The response above is an example from an actual successful end-to-end API test.*

## Example Queries

The following questions use the Nimbus Retail sample dataset.

| Category | Example Question |
|---|---|
| Refund Policy | What is our refund policy? |
| Latest Policy | What is the refund window under the latest refund policy? |
| Compliance | What are our company policies on compliance? |
| Human Resources | How many days of annual leave do interns get? |
| Travel | What is the hotel limit for grade G7 in a Tier 2 city? |
| IT Security | What should I do if I lose my laptop? |
| Security SOP | What does SOP-SEC-014 cover? |
| Learning & Development | What is the annual learning budget? |
| Vendor Management | What are the payment terms with Kaveri Logistics? |
| Procurement | When are supplier deliveries? |

### Example Question and Answer

**Question:**

What is the refund window under the latest refund policy?

**Answer:**

The latest refund policy is Version 2.0, effective 1 April 2026. It allows customers to request a refund within 14 days of delivery.

Key conditions include:

- Items must be unused and in their original packaging.
- Perishable goods and gift cards are non-refundable.
- Approved refunds are processed within 7 working days.
- No restocking fee applies.

**Source:** `Refund_Policy.pdf`

## Retrieval and Chunking Evaluation

The project includes an evaluation dataset containing representative questions and their expected source documents.

The retrieval evaluation script measures:

- **Document Precision@K:** The proportion of retrieved documents that are relevant.
- **Document Recall@K:** The proportion of expected relevant documents successfully retrieved.
- **Unique-document retrieval:** Evaluates results after duplicate chunks from the same document are removed.

Run the evaluation:

```bash
python -m tests.evaluate_retrieval
```

### Chunking Comparison

The project also includes an experimental comparison between character-based chunking and structure-aware chunking.

Run:

```bash
python -m tests.compare_chunking
```

The experiment compared both strategies using the same evaluation questions.

Observed results on the sample dataset:

| Metric | Character Chunking | Structure-Aware Chunking |
|---|---:|---:|
| Total chunks | 45 | 39 |
| Chunk count reduction | — | 13.33% |
| Retrieval results | Same on tested questions | Same on tested questions |

The structure-aware approach reduced the number of chunks while preserving the retrieval results for the four evaluation questions.

These results are specific to the sample dataset and do not establish that structure-aware chunking will always outperform character-based chunking.

### Version-Aware Retrieval Testing

The project includes tests for:

- Prioritizing the latest effective policy version.
- Preserving similarity-based ranking for ordinary queries.
- Retrieving a newer policy version even when it is absent from the initial semantic candidate list, provided another version of that policy is retrieved.

Run:

```bash
python -m tests.test_version_ranking
```

## Current Implementation Status

### Implemented

- [x] Google Drive OAuth authentication
- [x] Google Drive document discovery
- [x] PDF, Google Docs, and TXT text extraction
- [x] Text cleaning and normalization
- [x] Overlapping document chunking
- [x] Experimental structure-aware chunking
- [x] Document metadata extraction
- [x] Policy code, version, and effective-date identification
- [x] SentenceTransformers embedding generation
- [x] FAISS vector indexing and persistence
- [x] Semantic similarity retrieval
- [x] Document-level result deduplication
- [x] Version-aware policy retrieval and ranking
- [x] Gemini-powered grounded answer generation
- [x] Source filename and metadata reporting
- [x] FastAPI question-answering endpoint
- [x] FastAPI health-check endpoint
- [x] Google Drive synchronization endpoint
- [x] Retrieval evaluation dataset and evaluation script
- [x] Chunking comparison experiment
- [x] Document metadata extraction tests
- [x] Version-aware retrieval tests
- [x] End-to-end API testing

### Future Improvements

- [ ] Incremental document synchronization
- [ ] Automatic handling of updated, renamed, and deleted documents
- [ ] OCR support for scanned PDFs
- [ ] Hybrid search combining semantic and keyword retrieval
- [ ] Reranking for improved retrieval relevance
- [ ] More advanced answer faithfulness evaluation
- [ ] Improved source attribution
- [ ] Document-level access control
- [ ] Docker deployment and validation

## Known Limitations

- Scanned PDFs currently require OCR, which is not implemented.
- Encrypted and corrupted PDFs may fail during text extraction.
- The application currently uses local FAISS storage.
- Retrieval evaluation uses a small sample dataset and requires broader testing.
- Source reporting currently includes retrieved documents, not only documents directly cited by the generated answer.
- Document-level authorization and access-control filtering are not yet implemented.
- Incremental synchronization and automatic deletion handling are not yet implemented.
- The structure-aware chunker is experimental and may require improvements for complex document layouts.
- Docker deployment has not yet been validated.

## Dataset

The current implementation is tested using the Nimbus Retail sample dataset provided as part of the assignment.

The dataset contains fictional company documents covering:

- Human resources and employee policies
- Compliance policies
- Travel expenses
- Refund policies
- IT security
- Vendor management
- Procurement
- Compensation

The system is designed to accept different Google Drive folder IDs, allowing it to work with other document collections as well.

## Future Scope

The project can be extended with the following capabilities:

- **Incremental Synchronization:** Detect newly added, modified, renamed, and deleted Google Drive documents without rebuilding the entire vector index.
- **Advanced Retrieval:** Implement hybrid search, reranking, and metadata-based filtering to improve retrieval accuracy.
- **Improved Chunking:** Introduce more advanced structure-aware and table-aware chunking for better preservation of document context.
- **Document Version Management:** Identify outdated policies and prioritize the latest effective versions.
- **Evaluation Framework:** Expand the evaluation dataset to measure retrieval quality, answer relevance, and factual accuracy across a wider range of queries.
- **Access Control:** Apply document-level permissions before retrieved content is passed to the language model.
- **Scalability:** Explore production-grade vector databases and asynchronous ingestion pipelines.
- **Containerization:** Package the application using Docker for easier deployment.

## License

This project was developed as part of an AI Platform Engineering trial assignment.
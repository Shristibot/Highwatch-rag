# HiWatch-Rag

### A Google Drive-Powered Retrieval-Augmented Generation (RAG) System

HiWatch-Rag is a document-based question-answering system that connects to Google Drive, processes documents, stores their vector embeddings, and uses a Large Language Model (LLM) to generate context-aware answers.

The system follows a Retrieval-Augmented Generation (RAG) architecture, allowing users to ask natural-language questions and receive answers grounded in information retrieved from their documents.

## Problem Statement

Organizations store large amounts of information across PDFs, Google Docs, and text files. Finding specific information across these documents manually can be time-consuming.

HiWatch-Rag aims to simplify this process by:

- Connecting to a specified Google Drive folder.
- Extracting and processing documents automatically.
- Splitting documents into smaller, overlapping chunks.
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

## Core Architecture

The project follows a Retrieval-Augmented Generation (RAG) architecture:

1. **Document ingestion:** Fetch supported documents from Google Drive.
2. **Text extraction:** Extract readable content from PDFs, Google Docs, and TXT files.
3. **Preprocessing:** Clean extracted text and divide it into overlapping chunks.
4. **Embedding generation:** Convert chunks into numerical vectors using SentenceTransformers.
5. **Vector storage:** Store embeddings and associated metadata using FAISS.
6. **Retrieval:** Convert user queries into embeddings and retrieve the most relevant chunks.
7. **Answer generation:** Pass retrieved context to Gemini to generate grounded answers.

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
              Document Chunking
                       |
                       v
             Embedding Generation
                       |
                       v
                FAISS Index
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
Relevant Document Chunks
      |
      v
       Gemini LLM
      |
      v
  Generated Answer
  + Source Filenames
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
│   ├── __init__.py
│   └── main.py
│
├── tests/
│   ├── __init__.py
│   ├── test_drive.py
│   ├── test_google_drive.py
│   ├── test_extract.py
│   ├── test_clean.py
│   ├── test_chunk.py
│   ├── test_embeddings.py
│   ├── test_vector_store.py
│   ├── test_search.py
│   ├── test_ingest.py
│   ├── test_gemini.py
│   ├── test_gemini_config.py
│   └── inspect_chunks.py
│
├── vector_store/          # Generated FAISS data (ignored by Git)
├── data/
├── .env                   # Environment variables (not committed)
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
| `processing/ingest.py` | Coordinate the document ingestion pipeline |
| `embeddings/embed.py` | Generate vector embeddings |
| `vector_store/store.py` | Build, save, and load the FAISS index |
| `search/search.py` | Perform semantic similarity search |
| `rag/generator.py` | Generate answers using Gemini |
| `tests/` | Test individual components and the integrated pipeline |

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

The system recursively discovers supported documents inside the specified folder and its subfolders.

The folder ID is supplied dynamically, so the ingestion pipeline is not restricted to the Nimbus Retail sample dataset.

### 7. Run Component Tests

Run tests from the project root using Python's module execution syntax.

```bash
python -m tests.test_drive
python -m tests.test_google_drive
python -m tests.test_extract
python -m tests.test_clean
python -m tests.test_chunk
python -m tests.test_embeddings
python -m tests.test_vector_store
python -m tests.test_search
python -m tests.test_ingest
python -m tests.test_gemini_config
python -m tests.test_gemini
```

**Note:** Google Drive and Gemini tests require valid credentials and API configuration. The ingestion test uses the configured sample Drive folder ID in its test file.

## Example Queries

Once documents have been ingested and indexed, users can ask natural-language questions about their contents.

The following questions use the Nimbus Retail sample dataset:

| Category | Example Question |
|---|---|
| Refund Policy | What is our refund policy? |
| Compliance | What are our company policies on compliance? |
| Human Resources | How many earned leaves does an intern get? |
| Travel | What is the hotel limit for grade G7 in a Tier 2 city? |
| IT Security | What should I do if I lose my laptop? |
| Security SOP | What does SOP-SEC-014 cover? |
| Learning & Development | What is the annual learning budget? |
| Vendor Management | What are the payment terms with Kaveri Logistics? |
| Procurement | When are supplier deliveries? |
| Compensation | What is the CEO's salary? |

### Example Question and Answer

**Question:**

What is our refund policy?

**Example response:**

Nimbus Retail's latest refund policy (Version 2.0, effective 1 April 2026) allows customers to request a refund within 14 days of delivery.

Key conditions include:

- Items must be unused and in their original packaging.
- Perishable goods and gift cards are non-refundable.
- Approved refunds are processed to the original payment method within 7 working days.
- No restocking fee applies.

**Source:** `Refund_Policy.pdf`

*This example illustrates the expected answer format. Actual responses depend on the documents retrieved and supplied to the language model.*

## Current Implementation Status

### Implemented

- [x] Google Drive OAuth authentication
- [x] Recursive document discovery
- [x] PDF, Google Docs, and TXT text extraction
- [x] Text cleaning and normalization
- [x] Overlapping document chunking
- [x] SentenceTransformers embedding generation
- [x] FAISS vector indexing and storage
- [x] Semantic similarity search
- [x] Gemini-powered answer generation
- [x] Source filename extraction

### Planned Improvements

- [ ] FastAPI endpoints (`/sync-drive` and `/ask`)
- [ ] Incremental document synchronization
- [ ] Document update, rename, and deletion handling
- [ ] Improved retrieval relevance and ranking
- [ ] Duplicate document detection
- [ ] Policy version conflict resolution
- [ ] Automated retrieval evaluation
- [ ] Docker-based deployment

## Future Scope

The project can be extended with the following capabilities:

- **Incremental Synchronization:** Detect newly added, modified, renamed, and deleted Google Drive documents without rebuilding the entire vector index.
- **Advanced Retrieval:** Implement hybrid search, reranking, and metadata-based filtering to improve retrieval accuracy.
- **Improved Chunking:** Introduce structure-aware and table-aware chunking for better preservation of document context.
- **Document Version Management:** Identify outdated policies and prioritize the latest effective versions.
- **Evaluation Framework:** Build a test dataset to measure retrieval quality, answer relevance, and factual accuracy.
- **API Development:** Expose ingestion and question-answering functionality through FastAPI endpoints.
- **Containerization:** Package the application using Docker for easier deployment.
- **Scalability:** Explore production-grade vector databases and asynchronous ingestion pipelines.

## Known Limitations

- Scanned PDFs currently require OCR, which is not implemented.
- Encrypted and corrupted PDFs may fail during text extraction.
- Retrieval can return duplicate or outdated document content.
- Incremental synchronization and automated deletion handling are not yet implemented.
- The application currently uses local FAISS storage.
- FastAPI endpoints and Docker-based deployment are not yet implemented.

## Dataset

The current implementation is tested using the Nimbus Retail sample dataset provided as part of the assignment.

The dataset contains fictional company documents covering HR policies, compliance, travel expenses, IT security, refunds, and vendor management.

The system is designed to accept different Google Drive folder IDs, allowing it to work with other document collections as well.

## License

This project was developed as part of an AI Platform Engineering trial assignment.
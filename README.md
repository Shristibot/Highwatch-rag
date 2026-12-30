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
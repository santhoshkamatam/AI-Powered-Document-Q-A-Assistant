# AI-Powered Document Q&A Assistant

A learning-first starter project for building a Retrieval-Augmented Generation (RAG) application.

## Learning approach
Build each component yourself and understand it before adding frameworks:
1. Python project setup and file handling
2. PDF/DOCX/TXT text extraction
3. Text chunking and metadata
4. Embeddings
5. Vector search with FAISS
6. RAG with an LLM
7. Streamlit interface
8. Evaluation, security, tests, and deployment

## Setup

Requires Python 3.11 or 3.12.

### Windows PowerShell
```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
Copy-Item .env.example .env
python app.py
```

If you use Command Prompt:
```cmd
.venv\Scripts\activate.bat
copy .env.example .env
```

## Current status
This ZIP is a starter scaffold, not a finished AI application. The first milestone is to run `python app.py`, then implement the document reader in `src/document_loader.py`.

## Project structure
- `app.py`: application entry point
- `src/`: application modules
- `data/uploads/`: local documents (keep private)
- `vectorstore/`: generated vector index (not committed)
- `tests/`: automated tests
- `notebooks/`: optional experiments

Never commit API keys, private documents, `.env`, or personal data.


from pathlib import Path

from src.document_loader import load_document_pages
from src.chunking import split_documents
from src.embeddings import embed_texts
from src.retriever import build_index, search
from src.llm import generate_answer


def prepare_documents(file_paths):

    all_chunks = []

    for file_path in file_paths:

        documents = load_document_pages(file_path)

        chunks = split_documents(
            documents,
            chunk_size=1000,
            overlap=200
        )

        all_chunks.extend(chunks)

    if not all_chunks:
        raise ValueError("No readable document content found.")

    embeddings = embed_texts(
        [chunk["text"] for chunk in all_chunks]
    )

    index = build_index(embeddings)

    return index, all_chunks


def ask_question(index, chunks, question, top_k=10):

    query_embedding = embed_texts([question])[0]

    results = search(
        query_embedding,
        index,
        chunks,
        top_k=top_k
    )

    context_parts = []

    for result in results:

        source = result["source"]
        page = result["page"]

        location = (
            f"{source}, Page {page}"
            if page is not None
            else source
        )

        context_parts.append(
            f"Source: {location}\n"
            f"Content: {result['text']}"
        )

    context = "\n\n".join(context_parts)

    answer = generate_answer(
        question,
        context
    )

    return {
        "answer": answer,
        "sources": results
    }

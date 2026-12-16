
import faiss
import numpy as np


def build_index(embeddings):

    embeddings = np.asarray(
        embeddings,
        dtype="float32"
    )

    if embeddings.ndim != 2 or embeddings.shape[0] == 0:
        raise ValueError("Embeddings must be a non-empty 2D array")

    dimension = embeddings.shape[1]

    index = faiss.IndexFlatL2(dimension)

    index.add(embeddings)

    return index


def search(query_embedding, index, chunks, top_k=5):

    query_embedding = np.asarray(
        [query_embedding],
        dtype="float32"
    )

    if len(chunks) != index.ntotal:
        raise ValueError("Chunk count does not match FAISS index")

    k = min(top_k, index.ntotal)

    distances, indices = index.search(
        query_embedding,
        k
    )

    results = []

    for position, idx in enumerate(indices[0]):

        if idx == -1:
            continue

        chunk = chunks[idx]

        results.append({
            "text": chunk["text"],
            "source": chunk["source"],
            "page": chunk["page"],
            "distance": float(distances[0][position])
        })

    return results

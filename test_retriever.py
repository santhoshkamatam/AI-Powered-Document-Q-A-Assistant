
import numpy as np

from src.retriever import build_index, search


# Sample document chunks
chunks = [
    {
        "text": "Artificial Intelligence is a branch of computer science.",
        "source": "sample.txt",
        "page": None
    },
    {
        "text": "Machine Learning enables computers to learn patterns.",
        "source": "sample.txt",
        "page": None
    },
    {
        "text": "Generative AI can generate text and images.",
        "source": "sample.txt",
        "page": None
    }
]


# Sample embeddings for testing
embeddings = np.array([
    [1.0, 0.0, 0.0],
    [0.0, 1.0, 0.0],
    [0.0, 0.0, 1.0]
], dtype="float32")


# Build FAISS index
index = build_index(embeddings)


# Search
query_embedding = np.array([1.0, 0.0, 0.0])

results = search(
    query_embedding,
    index,
    chunks,
    top_k=2
)


print("\nFAISS RETRIEVAL SUCCESSFUL")

for i, result in enumerate(results, start=1):

    print(f"\nRESULT {i}")
    print("Text:", result["text"])
    print("Source:", result["source"])
    print("Page:", result["page"])
    print("Distance:", result["distance"])

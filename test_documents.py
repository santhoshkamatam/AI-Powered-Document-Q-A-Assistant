
from src.document_loader import load_document_pages
from src.chunking import split_documents

file_path = "data/uploads/sample.txt"

documents = load_document_pages(file_path)

chunks = split_documents(
    documents,
    chunk_size=500,
    overlap=100
)

print("\nDOCUMENT EXTRACTION SUCCESSFUL")

print("Total documents:", len(documents))
print("Total chunks:", len(chunks))

for i, chunk in enumerate(chunks, start=1):

    print(f"\nCHUNK {i}")
    print("Source:", chunk["source"])
    print("Page:", chunk["page"])
    print("Text:", chunk["text"])

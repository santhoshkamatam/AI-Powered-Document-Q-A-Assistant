
from pathlib import Path
from pypdf import PdfReader
from docx import Document


def load_document_pages(file_path):

    file_path = Path(file_path)

    if not file_path.exists():
        raise FileNotFoundError(
            f"Document not found: {file_path}"
        )

    extension = file_path.suffix.lower()

    documents = []

    # PDF: Extract each page separately
    if extension == ".pdf":

        reader = PdfReader(file_path)

        for page_number, page in enumerate(
            reader.pages, start=1
        ):

            text = page.extract_text() or ""

            if text.strip():

                documents.append({
                    "source": file_path.name,
                    "page": page_number,
                    "text": text
                })

    # DOCX: Extract paragraphs
    elif extension == ".docx":

        document = Document(file_path)

        text = "\n".join(
            paragraph.text
            for paragraph in document.paragraphs
            if paragraph.text.strip()
        )

        if text.strip():

            documents.append({
                "source": file_path.name,
                "page": None,
                "text": text
            })

    # TXT: Extract text
    elif extension == ".txt":

        text = file_path.read_text(
            encoding="utf-8"
        )

        if text.strip():

            documents.append({
                "source": file_path.name,
                "page": None,
                "text": text
            })

    else:

        raise ValueError(
            "Unsupported document format!"
        )

    return documents


# Backward-compatible function
def load_document(file_path):

    documents = load_document_pages(file_path)

    return "\n".join(
        document["text"]
        for document in documents
    )

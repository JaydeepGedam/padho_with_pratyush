from anyio import Path
from pypdf import PdfReader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from pathlib import Path

def load_document(file_path: str) -> dict:
    path = Path(file_path)

    if path.suffix.lower() == ".pdf":
        reader = PdfReader(file_path)

        pages = []

        for page_number, page in enumerate(reader.pages, start=1):
            pages.append({
                "page_number": page_number,
                "text": page.extract_text() or ""
            })

        return {
            "pages": pages,
            "metadata": {
                "source": path.name,
                "total_pages": len(pages)
            }
        }
    raise ValueError("Unsupported file format")

# def fixed_size_chunking(text: str, chunk_size: int, overlap: int) -> list[str]:
#     if chunk_size <= 0:
#         raise ValueError("chunk_size must be greater than zero")

#     if overlap < 0 or overlap >= chunk_size:
#         raise ValueError("overlap must be non-negative and smaller than chunk_size")
#     chunks = []
#     start = 0
#     while start < len(text):
#         end = min(start + chunk_size, len(text))
#         chunks.append(text[start:end])
#         start += chunk_size - overlap
#     return chunks


def recursive_chunking(text: str, chunk_size: int, overlap: int) -> list[str]:
    text_splitter = RecursiveCharacterTextSplitter(
        chunk_size=chunk_size,
        chunk_overlap=overlap,
        separators=[" ", ""]
    )
    return text_splitter.split_text(text)

def create_chunks(document: dict, chunk_size: int, overlap: int) -> list[dict]:
    metadata = document.get("metadata", {})
    all_chunks = []

    for page in document["pages"]:
        page_number = page["page_number"]
        text = page["text"]

        if not text.strip():
            continue

        chunks = recursive_chunking(text, chunk_size, overlap)

        for index, chunk in enumerate(chunks):
            all_chunks.append({
                "text": chunk,
                "metadata": {
                    **metadata,
                    "page_number": page_number,
                    "chunk_index": index
                }
            })

    return all_chunks
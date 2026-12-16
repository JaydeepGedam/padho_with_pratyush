from anyio import Path
from pypdf import PdfReader
from langchain_text_splitters import RecursiveCharacterTextSplitter

def load_document(file_path: str) -> dict:
    path = Path(file_path)

    if path.suffix.lower() == ".pdf":
        reader = PdfReader(file_path)
        pages = [page.extract_text() or "" for page in reader.pages]

        return {
            "text": "\n".join(pages),
            "metadata": {
                "source": path.name,
                "total_pages": len(pages)
            }
        }

    raise ValueError("Unsupported file format.")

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
    text = document.get("text", "")

    if not text.strip():
        raise ValueError("Document does not contain any text.")

    chunks = recursive_chunking(text, chunk_size, overlap)
    metadata = document.get("metadata", {})

    return [
        {
            "text": chunk,
            "metadata": {**metadata, "chunk_index": index}
        }
        for index, chunk in enumerate(chunks)
    ]
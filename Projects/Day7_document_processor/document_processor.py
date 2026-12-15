from pypdf import PdfReader
from langchain_text_splitters import RecursiveCharacterTextSplitter

def load_document(file_path: str) -> dict:
    if file_path.endswith('.pdf'):
        reader = PdfReader(file_path)
        text = ""
        for page in reader.pages:
            text += page.extract_text()
        return {"text": text}
    else:
        raise ValueError("Unsupported file format. Only PDF files are supported.")

def fixed_size_chunking(text: str, chunk_size: int, overlap: int) -> list[str]:
    if chunk_size <= 0:
        raise ValueError("chunk_size must be greater than zero")

    if overlap < 0 or overlap >= chunk_size:
        raise ValueError("overlap must be non-negative and smaller than chunk_size")
    chunks = []
    start = 0
    while start < len(text):
        end = min(start + chunk_size, len(text))
        chunks.append(text[start:end])
        start += chunk_size - overlap
    return chunks


def recursive_chunking(text: str, chunk_size: int, overlap: int) -> list[str]:
    text_splitter = RecursiveCharacterTextSplitter(
        chunk_size=chunk_size,
        chunk_overlap=overlap,
        separators=[" ", ""]
    )
    return text_splitter.split_text(text)

def create_chunks(document: dict, chunk_size: int, overlap: int) -> list[dict]:
    text = document.get("text", "")
    if not text:
        raise ValueError("Document does not contain any text.")
    
    chunks = recursive_chunking(text, chunk_size, overlap)
    return [{"chunk": chunk} for chunk in chunks]
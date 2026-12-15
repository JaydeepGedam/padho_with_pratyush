from document_processor import load_document, create_chunks

if __name__ == "__main__":
    file_path = "sample.pdf"
    document_data = load_document(file_path)
    print(create_chunks(document_data, chunk_size=1000, overlap=200))
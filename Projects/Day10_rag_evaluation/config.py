from dotenv import load_dotenv
import os

load_dotenv()

qdrant_api_key = os.getenv("qdrant_api_key")
qdrant_url = os.getenv("qdrant_endpoint")
groq_api_key = os.getenv("groq_api_key")

if not qdrant_api_key or not qdrant_url:
    raise ValueError("Key/url kaha hai bhai/behen")

from qdrant_client import QdrantClient
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Qdrant Cloud connection
client = QdrantClient(
    url=os.getenv("QDRANT_URL"),
    api_key=os.getenv("QDRANT_API_KEY")
)

# Create collection
client.recreate_collection(
    collection_name="book_vectors",
    vector_size=1536,  # jitne dimension aapke embeddings ke hain
    distance="Cosine"
)

print("Collection 'book_vectors' created successfully!")

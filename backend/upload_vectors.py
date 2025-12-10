from qdrant_client import QdrantClient
from qdrant_client.models import PointStruct
import json
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Qdrant setup
client = QdrantClient(
    url=os.getenv("QDRANT_URL"),
    api_key=os.getenv("QDRANT_API_KEY")
)

# Load book content
with open("book_content.json", "r") as f:
    chapters = json.load(f)

# Convert chapters to vectors & upload
for i, chapter in enumerate(chapters):
    client.upsert(
        collection_name="book_vectors",
        points=[
            PointStruct(id=i, vector=chapter['embedding'], payload={"text": chapter['text']})
        ]
    )

print("All book chapters uploaded successfully!")

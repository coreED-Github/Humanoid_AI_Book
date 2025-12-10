from qdrant_client import QdrantClient
from qdrant_client.models import PointStruct
import json

# Qdrant setup
client = QdrantClient(url="https://c3c8ae0a-7028-44c6-a0d7-1813a2bd4c99.us-east4-0.gcp.cloud.qdrant.io", api_key="eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJhY2Nlc3MiOiJtIn0.iD1enDMM-ba8fUyetHh_6Fwpii4JwUpYnpc4GWNyFiA")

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
# client.upsert(
#     collection_name="book_vectors",
#     points=[
#         PointStruct(id=i, vector=chapter['embedding'], payload={"text": chapter['text']})
#     ]
# )

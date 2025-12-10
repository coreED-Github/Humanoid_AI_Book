# from qdrant_client import QdrantClient
# from qdrant_client.models import VectorParams

# client = QdrantClient(
#     url="https://c3c8ae0a-7028-44c6-a0d7-1813a2bd4c99.us-east4-0.gcp.cloud.qdrant.io",
#     api_key="eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJhY2Nlc3MiOiJtIn0.iD1enDMM-ba8fUyetHh_6Fwpii4JwUpYnpc4GWNyFiA"
# )

# # Collection create karna
# client.recreate_collection(
#     collection_name="book_vectors",
#     vectors_config=VectorParams(size=768, distance="Cosine")  # size=embedding dimension
# )
# print("Collection created successfully!")
from qdrant_client import QdrantClient

# Qdrant Cloud connection
client = QdrantClient(
    url="https://c3c8ae0a-7028-44c6-a0d7-1813a2bd4c99.us-east4-0.gcp.cloud.qdrant.io",
    api_key="eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJhY2Nlc3MiOiJtIn0.iD1enDMM-ba8fUyetHh_6Fwpii4JwUpYnpc4GWNyFiA"
)

# Create collection
client.recreate_collection(
    collection_name="book_vectors",
    vector_size=1536,  # jitne dimension tumhare embeddings ke hain
    distance="Cosine"
)

print("Collection 'book_vectors' created successfully!")

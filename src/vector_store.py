from qdrant_client import QdrantClient
from qdrant_client import models
from qdrant_client.models import VectorParams, Distance, PointStruct
from embed import embed_query, embed_chunks

client = QdrantClient(path="./qdrant_data")
# client.create_collection(
#     collection_name="fund_chunks",
#     vectors_config=VectorParams(size=384, distance=Distance.COSINE),
# )

def upsert_chunks(chunks):
    points = []
    for i,chunk in enumerate(chunks):
        points.append(
            PointStruct(
                id = i,
                vector = chunks[i]["vector"],
                payload = {"text": chunk["text"]}
        ))
    client.upsert(
        collection_name="fund_chunks",
        points=points)

def search(client, query_vector, k=3):
    results = client.query_points(
        collection_name="fund_chunks",
        query=query_vector,
        limit=k
    )
    return results.points 
test_chunks = [
    {"text": "Revenue grew 12% in FY2024.", "source": "test", "chunk_index": 0},
    {"text": "Sales increased by twelve percent this year.", "source": "test", "chunk_index": 1},
    {"text": "The company's gross profit margin improved.", "source": "test", "chunk_index": 2},
    {"text": "The cat sat on the windowsill.", "source": "test", "chunk_index": 3},
]
chun = embed_chunks(test_chunks)
upsert_chunks(chun)
query = "What was the revenue growth?"
query_vector = embed_query(query)
search_results = search(client, query_vector, k=3)
for result in search_results:
    print(f"Score: {result.score:.4f}, Text: {result.payload['text']}\n")



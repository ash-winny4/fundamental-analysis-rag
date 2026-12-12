from qdrant_client import QdrantClient
from qdrant_client import models
from qdrant_client.models import VectorParams, Distance, PointStruct
from embed import embed_query, embed_chunks

client = QdrantClient(path="./qdrant_data")
#if not client.collection_exists(collection_name="fund_chunks"):
#     client.create_collection(
#         collection_name="fund_chunks",
#         vectors_config=VectorParams(size=384, distance=Distance.COSINE),
#     )
# client.create_collection(
#     collection_name="fund_chunks",
#     vectors_config=VectorParams(size=384, distance=Distance.COSINE),
# )

def upsert_chunks(chunks):
    if not collection_is_there():
        client.create_collection(
            collection_name="fund_chunks",
            vectors_config=VectorParams(size=384, distance=Distance.COSINE),
        )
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

def collection_is_there():
    return client.collection_exists(collection_name="fund_chunks")
    





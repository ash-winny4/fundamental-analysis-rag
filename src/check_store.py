from vector_store import client as qdrant

print(qdrant.count("fund_chunks"))
points, _ = qdrant.scroll("fund_chunks", limit=10, with_payload=True, with_vectors=False)
for p in points:
    print(p.id, p.payload.get("source"), "|", p.payload["text"][:80])
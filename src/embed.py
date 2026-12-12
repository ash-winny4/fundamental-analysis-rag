import numpy as np
from fastembed import TextEmbedding

model = TextEmbedding(model_name="BAAI/bge-small-en-v1.5")


def cosine_similarity(a, b):
    return np.dot(a, b) / (np.linalg.norm(a) * np.linalg.norm(b))


def embed_chunks(chunks: list[dict]) -> list[dict]:
    """Take chunk dicts (with a 'text' key), attach a 'vector' key to each."""
    texts = [c["text"] for c in chunks]
    vectors = list(model.embed(texts))
    for chunk, vector in zip(chunks, vectors): #enumerate in both lists a5t the same time
        chunk["vector"] = vector
    return chunks


def embed_query(query: str):
    """Prefix + embed a single query string."""
    prefixed = "Represent this sentence for searching relevant passages: " + query
    return list(model.embed([prefixed]))[0]


def topk(query_vector, chunks: list[dict], k: int = 3) -> list[dict]:
    """Return top-k chunks by cosine similarity to query_vector."""
    scores = [cosine_similarity(query_vector, c["vector"]) for c in chunks]
    top_k_indices = np.argsort(scores)[-k:][::-1]

    results = []
    for i in top_k_indices:
        chunk = chunks[i].copy()
        chunk["score"] = scores[i]
        results.append(chunk)
    return results


#if __name__ == "__main__":
#     test_chunks = [
#         {"text": "Revenue grew 12% in FY2024."},
#         {"text": "Sales increased by twelve percent this year."},
#         {"text": "The company's gross profit margin improved."},
#         {"text": "The cat sat on the windowsill."},
#     ]
#     test_chunks = embed_chunks(test_chunks)
#     q_vector = embed_query("What was the revenue growth?")
#     print(topk(q_vector, test_chunks, k=3))
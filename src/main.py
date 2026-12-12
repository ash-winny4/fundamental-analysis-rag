from google import genai
from dotenv import load_dotenv
import os
from ingest import extract_from_pdf
from chunk import structure_aware_chunking_time
from embed import embed_chunks,embed_query, topk, cosine_similarity
from vector_store import upsert_chunks, search
from vector_store import client as qdrant
from generate_once import gemini


def ask(query):
    query_vector = embed_query(query)
    search_results = search(qdrant, query_vector, k=3)

    texts = [result.payload['text'] for result in search_results]

    prompt = f'''
    Answer the question based on the context below, and if the question can't be answered based on the context, say "I don't know". Also any occurence of ■ is to be considered as ₹
    Context: {texts}
    Question: {query}
    '''

    response = gemini.models.generate_content(
        model="gemini-2.5-flash",
        contents=prompt
    )
    return {
        "text": response.text
    }

def check():
    if qdrant.collection_exists(collection_name="fund_chunks"):
        return True
    return False


if __name__=="__main__":
    if qdrant.collection_exists(collection_name="fund_chunks"):
        print("Collection exists. Skipping ingestion.")
    else:
        text = extract_from_pdf()
        chunks = structure_aware_chunking_time(text, 1000)
        chunks = embed_chunks(chunks)
        upsert_chunks(chunks)
    while True:
        query = input("Enter your query: (type quit to exit) \n")
        if query.lower() == "quit":
            break
        answer = ask(query)
        print(answer["text"])
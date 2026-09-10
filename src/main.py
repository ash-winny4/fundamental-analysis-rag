from google import genai
from dotenv import load_dotenv
import os
from ingest import extract_from_pdf
from chunk import structure_aware_chunking_time
from embed import embed_chunks,embed_query, topk, cosine_similarity

load_dotenv() 
from embed import model, topk,cosine_similarity
API_KEY = os.getenv("GEMINI_API_KEY")
client = genai.Client(api_key=API_KEY)


text = extract_from_pdf()
chunks = structure_aware_chunking_time(text, 1000)
chunks = embed_chunks(chunks)
query = input("Enter your query: \n")
query_vector = embed_query(query)
similar_texts = topk(query_vector, chunks, k=3)
for i in similar_texts:
    print(f"Score: {i['score']:.4f}, Text: {i['text']}\n")

texts = [i['text'] for i in similar_texts] #og similar_texts has vecotrs in it as well, so text extracted

prompt = f'''
Answer the question based on the context below, and if the question can't be answered based on the context, say "I don't know".
Context: {texts}
Question: {query}
'''
print(repr(prompt))

response = client.models.generate_content(
    model="gemini-2.5-flash",
    contents=prompt
)
print(response.text)

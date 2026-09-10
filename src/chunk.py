from ingest import extract_from_pdf
import nltk 
nltk.download('punkt')
nltk.download('punkt_tab')
from nltk.tokenize import sent_tokenize


def fixedchunking_time(text,chunk_size,overlap):
    chunks = []
    start = 0
    while start < len(text):
        end = start + chunk_size
        chunk = text[start:end]
        chunks.append(chunk)
        start = end - overlap
    return chunks
def structure_aware_chunking_time(text,chunk_size):
    chunks = []
    start = 0
    current_length = 0
    sentences = sent_tokenize(text)
    chunk = [] #lst instead of string to do overlap next maybe idk
    for sentence in sentences:
        if current_length + len(sentence) <= chunk_size:
            chunk.append(sentence)
            current_length += len(sentence)
        else:
            chunks.append(chunk)
            chunk = [sentence] #basicallt reset the chunker
            current_length = len(sentence)

    if chunk:
        chunks.append(chunk)
    #chunks is a 2d list ok!!!!!!
    result = [] #list of dictionaries 
    for i,sentence in enumerate(chunks):
        result.append({"text": " ".join(sentence),
                       "chunkindex": i})

    return result


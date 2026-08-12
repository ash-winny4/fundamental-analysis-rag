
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
        if len(chunk) + len(sentence) <= chunk_size:
            chunk.append(sentence)
            current_length += len(sentence)
        else:
            chunks.append(chunk)
            chunk = [sentence] #basicallt reset the chunker
            current_length = len(sentence)

    if chunk:
        chunks.append(chunk)

    return chunks

text = '''Questions to actually sit with while you implement this (this is the learning, not the loop above):
Chars or tokens? Tokens are more meaningful for LLM context limits, but chars are simpler to start with — you can switch later.
What happens at the very last chunk, when there's less text left than chunk_size? Does your loop handle that without crashing or producing a tiny useless fragment?
Should overlap be measured before or after you've already made the previous cut? (This is where off-by-one bugs live — worth debugging yourself.'''
#sentences = sent_tokenize(text)
#x = chunking_time(text, 100, 50)
x = structure_aware_chunking_time(text, 100)
for i in x:
    print(i)
    print("------")
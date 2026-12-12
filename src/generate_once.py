import os
from dotenv import load_dotenv
from google import genai

load_dotenv()
gemini = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))
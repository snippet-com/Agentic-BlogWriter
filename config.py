import os
from google import genai

client = genai.Client()

MODEL_NAME = "gemini-2.5-flash"

MEMORY_FILE = "conversation_memory.json"
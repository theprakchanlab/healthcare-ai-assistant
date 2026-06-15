from dotenv import load_dotenv
import os

load_dotenv()

print("Key Found:", bool(os.getenv("OPENAI_API_KEY")))
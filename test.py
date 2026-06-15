# test.py
# Day 1 test using Google Gemini (FREE - no card needed)

import os
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain.schema import HumanMessage

# Load API key from .env file
load_dotenv()

# Check key is loading correctly
key = os.getenv("GOOGLE_API_KEY")
print("Key loaded:", key[:10] if key else "NOT FOUND - check your .env file")

# Create connection to Gemini
llm = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash",   # updated model name
    temperature=0
)

# Send a message and get reply
response = llm.invoke([
    HumanMessage(content="Hello! Tell me one sentence about healthcare AI.")
])

# Print the reply
print("AI replied:", response.content)
print("---")
print("Day 1 complete. Gemini is working on your laptop.")
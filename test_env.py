import os
from dotenv import load_dotenv

# Load variables from .env
load_dotenv()

# Read the API key
api_key = os.getenv("GEMINI_API_KEY")

# Check whether it exists
if api_key:
    print("Gemini API key loaded successfully!")
else:
    print("API key not found!")
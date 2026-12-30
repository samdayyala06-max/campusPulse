from google import genai
from dotenv import load_dotenv

# Load API key
load_dotenv()

# Create Gemini client
client = genai.Client()

# Send request
response = client.models.generate_content(
    model="gemini-3.5-flash-lite",
    contents="Explain Python in 3 simple sentences."
)

# Display response
print(response.text)

client.close()
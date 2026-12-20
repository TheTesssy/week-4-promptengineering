
from dotenv import load_dotenv
from google import genai

load_dotenv()

client = genai.Client()

response = client.interactions.create(
    model="gemini-3.8-flash",
    input="Explain artificial intelligence in two simple sentences."
)

print(response.output_text)

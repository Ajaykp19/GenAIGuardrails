# app/model_client.py
import os
from dotenv import load_dotenv
from google import genai
from google.genai.errors import APIError

# Load .env variables
load_dotenv()
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

def call_llm(prompt: str) -> str:
    if not GEMINI_API_KEY:
        return "Error: GEMINI_API_KEY not set."

    try:
        # Initialize Gemini client with API key
        client = genai.Client(api_key=GEMINI_API_KEY)

        response = client.models.generate_content(
            model="gemini-2.5-flash",  # latest recommended model
            contents=[
                {
                    "role": "user",
                    "parts": [{"text": prompt}]
                }
            ],
            config={
                "temperature": 0.7,
                "max_output_tokens": 500
            }
        )

        return response.text

    except APIError as e:
        return f"Gemini APIError: {e}"
    except Exception as e:
        return f"Unexpected error: {e}"

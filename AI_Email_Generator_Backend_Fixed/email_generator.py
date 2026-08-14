import os
from dotenv import load_dotenv
from google import genai

load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise RuntimeError(
        "GEMINI_API_KEY is missing. Add it to .env locally or "
        to Render Environment Variables."
    )

client = genai.Client(api_key=api_key)

# Current Gemini Flash model suitable for text generation.
MODEL_NAME = os.getenv("GEMINI_MODEL", "gemini-2.5-flash")


def generate_email_content(prompt: str) -> str:
    """Generate an email using the Gemini API."""
    if not prompt.strip():
        raise ValueError("Prompt cannot be empty.")

    response = client.models.generate_content(
        model=MODEL_NAME,
        contents=prompt
    )

    text = getattr(response, "text", None)

    if not text:
        raise RuntimeError("Gemini returned an empty response.")

    return text.strip()

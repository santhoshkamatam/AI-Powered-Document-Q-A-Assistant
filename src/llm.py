
import os
from dotenv import load_dotenv
from google import genai
from google.genai.errors import ServerError

load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise ValueError("GEMINI_API_KEY not found in .env file")

client = genai.Client(api_key=api_key)


def generate_answer(question, context=""):

    prompt = f"""
    You are a helpful AI document assistant.

    Answer using only the provided context.
    If the answer is not available, say so clearly.
    Do not invent information.

    Context:
    {context}

    Question:
    {question}

    Answer:
    """

    try:
        response = client.models.generate_content(
            model="gemini-3.8-flash",
            contents=prompt,
            config={
                "temperature": 0.2
            }
        )

    except ServerError as error:

        if error.code != 503:
            raise

        print("Primary model unavailable. Trying fallback model...")

        response = client.models.generate_content(
            model="gemini-3.5-flash-lite",
            contents=prompt,
            config={
                "temperature": 0.2
            }
        )

    return response.text

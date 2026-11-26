# chatbot/chatbot_engine.py

import google.generativeai as genai
import os
from dotenv import load_dotenv

# Load API key from .env
load_dotenv()
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

# Configure the Gemini client
genai.configure(api_key=GEMINI_API_KEY)

def get_chat_response(prompt: str) -> str:
    try:
        model = genai.GenerativeModel("gemini-1.5-flash")  # ✅ updated model name
        response = model.generate_content(prompt)
        return response.text.strip()
    except Exception as e:
        return f"❌ Error: {str(e)}"

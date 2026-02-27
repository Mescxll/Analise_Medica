import os
import json
from dotenv import load_dotenv
from google import genai
from google.genai import types

load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise ValueError("Chave API não encontrada")

client = genai.Client(api_key=api_key)


def analyze_with_llm(content: str) -> str:
    try:
        response = client.models.generate_content(
            model="gemini-flash-latest",
            contents=content,
            config=types.GenerateContentConfig(
                temperature=0,
                response_mime_type="application/json"
            )
        )

        return response.text

    except Exception as e:
        return json.dumps({
            "erro_modelo": str(e),
            "tem_hipertensao": None,
            "confianca": "Erro"
        })
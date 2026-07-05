import requests

from config import MODEL, OLLAMA_URL


def ask_llm(prompt: str) -> str:
    payload = {
        "model": MODEL,
        "prompt": prompt,
        "stream": False,
    }

    try:
        response = requests.post(
            OLLAMA_URL,
            json=payload,
            timeout=300,
        )

        response.raise_for_status()

        result = response.json()

        return result["response"]

    except Exception as e:
        return f"Ollama Error: {str(e)}"
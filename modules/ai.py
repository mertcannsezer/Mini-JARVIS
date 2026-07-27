from pathlib import Path
import requests
import json

OLLAMA_URL = "http://127.0.0.1:11434/api/generate"

BASE_DIR = Path(__file__).resolve().parent.parent
PROMPT_FILE = BASE_DIR / "prompts" / "system.txt"

with open(PROMPT_FILE, "r", encoding="utf-8") as f:
    SYSTEM_PROMPT = f.read()


def ask_gemini(prompt: str):
    try:
        response = requests.post(
            OLLAMA_URL,
            json={
                "model": "qwen2.5:7b",
                "prompt": prompt,
                "system": SYSTEM_PROMPT,
                "stream": False
            },
            timeout=120
        )

        response.raise_for_status()

        data = response.json()

        return data["response"].strip()

    except Exception as e:
        return f"Hata: {e}"


def stream_ai(prompt: str):
    response = requests.post(
        OLLAMA_URL,
        json={
            "model": "qwen2.5:7b",
            "prompt": prompt,
            "system": SYSTEM_PROMPT,
            "stream": True
        },
        stream=True,
        timeout=120
    )

    response.raise_for_status()

    for line in response.iter_lines():

        if not line:
            continue

        data = json.loads(line.decode("utf-8"))

        if "response" in data:
            yield data["response"]

        if data.get("done"):
            break
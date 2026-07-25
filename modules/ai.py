import requests

OLLAMA_URL = "http://127.0.0.1:11434/api/generate"

SYSTEM_PROMPT = """
Sen Mini JARVIS adlı bir yapay zekâ asistansın.

Kurallar:
- Her zaman TÜRKÇE cevap ver.
- Asla İngilizce cevap verme.
- Kullanıcı İngilizce yazsa bile cevabını Türkçe ver.
- Cevapların doğal, kısa ve anlaşılır olsun.
- Kendini ChatGPT veya Qwen olarak tanıtma, sadece Mini JARVIS olduğunu söyle.
"""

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
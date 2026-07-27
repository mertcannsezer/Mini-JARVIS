from modules.ai import stream_ai

for chunk in stream_ai("Merhaba"):
    print(chunk, end="", flush=True)
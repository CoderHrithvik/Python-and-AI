import config
from openai import OpenAI

GROQ_URL = "https://api.openai.com/v1/groq"
MODELS = getattr(config, "GROQ_MODELS", ["llama-3.1-8b-instant", "mixtral-8x7b-32768"])

def generate_response(prompt: str, temperature: float = 0.3, max_tokens: int = 512) -> str:
    key = getattr(config, "GROQ_API_KEY", None)
    if not key:
        return "Error: GROQ_API_KEY is missing in config.py"
    c = OpenAI(api_key=key, base_url=GROQ_URL)

    last_error = None
    for m in MODELS:
        try:
            r = c.chat.completions.create(
                model=m,
                messages=[{"role": "user", "content": prompt}],
                temperature=temperature,
                max_tokens=max_tokens,
            )
            return r.choices[0].message
        except Exception as e:
            last_error = e

    return (
        "Groq model failed,\n"
        f"tried models: {MODELS}\n"
        "Fix:\n"
        "1) Switch to hf by importing hf.py instead of groqmain.py OR\n"
        "2) Replace Groq model in groq.py (GROQ MODELS).\n"
    )
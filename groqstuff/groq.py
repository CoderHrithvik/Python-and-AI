<<<<<<< HEAD
# groq.py
import config
from openai import OpenAI

GROQ_URL = "https://api.groq.com/openai/v1"
MODELS = getattr(config, "GROQ_MODELS", ["llama-3.1-8b-instant", "mixtral-8x7b-32768"])

def generate_response(prompt: str, temperature: float = 0.3, max_tokens: int = 512) -> str:
    key = getattr(config, "GROQ_API_KEY", None)
    if not key:
        return "Error: GROQ_API_KEY missing in config.py"

    client = OpenAI(api_key=key, base_url=GROQ_URL)
    last_err = None

    for m in MODELS:
        try:
            r = client.chat.completions.create(
                model=m,
                messages=[{"role": "user", "content": prompt}],
                temperature=temperature,
                max_tokens=max_tokens,
=======
import configgroq
from openai import OpenAI # type: ignore

GROQ_URL = "https://api.groq.ai/v1"
MODELS = getattr(configgroq, "GROQ_MODELS", ["llamma-3.1-8b-instant", "mixtral-8x7b-32768"])

def generate_response(prompt: str, temperature: float = 0.3, max_tokens: int = 512) -> str:
    key = getattr(configgroq, "GROQ_API_KEY", None)
    if not key:
        return "Error: GROQ_API_KEY missing in configgroq.py"
    c = OpenAI(api_key=key, base_url=GROQ_URL)

    last_error = None
    for m in MODELS:
        try:
            r = c.chat.completions.create(
                model=m,
                messages=[{"role": "user", "content": prompt}],
                temperature=temperature,
                max_tokens=max_tokens
>>>>>>> b25c1d2bc58801d02208b910044ddf3088f18125
            )
            return r.choices[0].message.content
        except Exception as e:
            last_err = e
<<<<<<< HEAD

    return (
        "Groq model failed.\n"
        f"Tried models: {MODELS}\n"
        "Fix:\n"
        "1) Switch to hf by importing hf.py in main.py OR\n"
        "2) Replace Groq model in groq.py (GROQ_MODELS).\n"
        f"Details: {type(last_err).__name__}: {last_err}"
    )
=======
    
    return (
        "Groq models failed.\n"
        f"Tried models: {MODELS}\n"
        "Fix:\n"
        "1) Switch to hf by importing hf.py in main.py OR\n"
        "2) Replace Groq models in groq.py (GROQ_MODELS).\n"
        f"Details: {type(last_err).__name__}: {last_err}"
    )
>>>>>>> b25c1d2bc58801d02208b910044ddf3088f18125

<<<<<<< HEAD
# hf.py
import config
from huggingface_hub import InferenceClient

MODELS = getattr(config, "HF_MODELS", ["meta-llama/Llama-3.1-8B-Instruct"])

def generate_response(prompt: str, temperature: float = 0.3, max_tokens: int = 512) -> str:
    key = getattr(config, "HF_API_KEY", None)
    if not key:
        return "Error: HF_API_KEY missing in config.py"

    last_err = None

    for m in MODELS:
        try:
            client = InferenceClient(model=m, token=key)
            r = client.chat_completion(
                messages=[{"role": "user", "content": prompt}],
                temperature=temperature,
                max_tokens=max_tokens,
=======
import configgroq
from huggingface_hub import InferenceClient

MODELS = getattr(
    configgroq,
    "HF_MODELS",
    ["meta-llama/Llama-3.1-8B-Instruct"],
)

def generate_response(prompt: str, temperature: float = 0.3, max_tokens: int = 512) -> str:
    key = getattr(configgroq, "HF_API_KEY", None)
    if not key:
        return "Error: HF_API_KEY missing in configgroq.py"
    
    last_err = None
    for m in MODELS:
        try:
            c = InferenceClient(model=m,token=key)
            r = c.chat_completions(
                messages=[{"role": "user", "content": prompt}],
                temperature=temperature,
                max_tokens=max_tokens
>>>>>>> b25c1d2bc58801d02208b910044ddf3088f18125
            )
            return r.choices[0].message.content
        except Exception as e:
            last_err = e

    return (
<<<<<<< HEAD
        "Hugging Face model failed.\n"
        f"Tried models: {MODELS}\n"
        "Fix:\n"
        "1) Switch to Groq by importing groq.py in main.py OR\n"
        "2) Replace HF model in hf.py (HF_MODELS).\n"
        f"Details: {type(last_err).__name__}: {last_err}"
    )
=======
        "Hugging Face models failed.\n"
        f"Tried models: {MODELS}\n"
        "Fix:\n"
        "1) Switch to groq by importing groq.py in main.py OR\n"
        "2) Replace Hugging Face models in hf.py (HF_MODELS).\n"
        f"Details: {type(last_err).__name__}: {last_err}"
    )
>>>>>>> b25c1d2bc58801d02208b910044ddf3088f18125

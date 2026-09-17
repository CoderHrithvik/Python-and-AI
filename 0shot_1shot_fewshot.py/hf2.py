import config
from huggingface_hub import InferenceClient

MODELS = getattr(
    config,
    "HF_MODELS",
    ["meta-llama/Llama-3.1-8B-instruct",],
)

def generate_response(prompt: str, temperature: float = 0.3, max_tokens: int = 512) -> str:
    key = getattr(config, "HF_API_KEY", None)
    if not key:
        return "Error: HF_API_KEY is missing in config.py"
    
    last_err = None
    for m in MODELS:
        try:
            c = InferenceClient(token=key, model=m)
            r = c.chat_completion(
                messages=[{"role": "user", "content": prompt}],
                temperature=temperature,
                max_tokens=max_tokens,
            )
            return r.choices[0].message
        except Exception as e:
            last_err = e

    return (
        "Hugging Face model failed,\n"  
        f"tried models: {MODELS}\n"
        "Fix:\n"
        "1) Switch to groq by importing groq.py in groqmain.py OR\n"
        "2) Replace Hugging Face model in hf.py (HF_MODELS).\n"
        f"Details: {type(last_err).__name__}: {last_err}"
    ) 
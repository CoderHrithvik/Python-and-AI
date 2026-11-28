# hf.py
# Hugging Face integration

import config
from huggingface_hub import InferenceClient

MODELS = getattr(
    config,
    "HF_MODELS",
    ["meta-llama/Llama-3.1-8B-Instruct"]
)


def generate_response(
    prompt: str,
    temperature: float = 0.3,
    max_tokens: int = 512
) -> str:

    key = getattr(config, "HF_API_KEY", None)

    if not key:
        return "Error: HF_API_KEY is missing from your .env file."

    last_error = None

    for model in MODELS:
        try:
            client = InferenceClient(
                model=model,
                token=key
            )

            response = client.chat_completion(
                messages=[
                    {
                        "role": "user",
                        "content": prompt
                    }
                ],
                temperature=temperature,
                max_tokens=max_tokens
            )

            return response.choices[0].message.content

        except Exception as error:
            last_error = error

    return (
        "Hugging Face model failed.\n\n"
        f"Tried models: {MODELS}\n\n"
        "Check that your HF_API_KEY is correct and "
        "that the selected model is available.\n\n"
        f"Details: {type(last_error).__name__}: {last_error}"
    )
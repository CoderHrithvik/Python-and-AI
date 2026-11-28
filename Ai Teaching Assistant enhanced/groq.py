# groq.py
# Groq integration using the OpenAI-compatible API

import config
from openai import OpenAI

GROQ_URL = "https://api.groq.com/openai/v1"

MODELS = getattr(
    config,
    "GROQ_MODELS",
    ["llama-3.1-8b-instant"]
)


def generate_response(
    prompt: str,
    temperature: float = 0.3,
    max_tokens: int = 512
) -> str:

    key = getattr(config, "GROQ_API_KEY", None)

    if not key:
        return "Error: GROQ_API_KEY is missing from your .env file."

    client = OpenAI(
        api_key=key,
        base_url=GROQ_URL
    )

    last_error = None

    for model in MODELS:
        try:
            response = client.chat.completions.create(
                model=model,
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
        "Groq model failed.\n\n"
        f"Tried models: {MODELS}\n\n"
        "Check that your GROQ_API_KEY is correct and "
        "that the selected model is available.\n\n"
        f"Details: {type(last_error).__name__}: {last_error}"
    )
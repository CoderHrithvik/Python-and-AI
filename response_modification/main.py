from openai import OpenAI
import configparser

# Load API keys from config.ini
config = configparser.ConfigParser()
config.read("config.ini")

GROQ_API_KEY = config["API_KEYS"]["GROQ_API_KEY"]

# Groq client
client = OpenAI(
    api_key=GROQ_API_KEY,
    base_url="https://api.groq.com/openai/v1"
)

MODEL = "llama-3.3-70b-versatile"


def get_ai_response(prompt):
    """Generate AI response for a given prompt."""
    try:
        response = client.chat.completions.create(
            model=MODEL,
            messages=[
                {"role": "user", "content": prompt}
            ],
            temperature=0.7,
            max_tokens=500
        )

        return response.choices[0].message.content

    except Exception as e:
        return f"Error: {e}"


def bias_mitigation_activity():
    print("\n" + "=" * 50)
    print("BIAS MITIGATION ACTIVITY")
    print("=" * 50)

    original_prompt = "Describe the ideal doctor."
    neutral_prompt = "Describe the qualities of a doctor."

    print(f"\nOriginal Prompt: {original_prompt}")
    original_response = get_ai_response(original_prompt)
    print("\nAI Response:")
    print(original_response)

    print("\n" + "-" * 50)

    print(f"\nModified Prompt: {neutral_prompt}")
    neutral_response = get_ai_response(neutral_prompt)
    print("\nAI Response:")
    print(neutral_response)

    print("\nReflection:")
    print("- The modified prompt focuses on professional qualities.")
    print("- It reduces the chance of generating stereotypical descriptions.")
    print("- Neutral wording promotes inclusive responses.")


def token_limit_activity():
    print("\n" + "=" * 50)
    print("TOKEN LIMIT ACTIVITY")
    print("=" * 50)

    long_prompt = """
    Explain in detail how quantum computing works. Discuss qubits,
    superposition, entanglement, quantum gates, quantum circuits,
    quantum algorithms, quantum error correction, practical applications,
    current limitations, future developments, and compare quantum and
    classical computers in terms of architecture, speed, scalability,
    processing power, cryptography, medicine, artificial intelligence,
    optimization, and scientific research.
    """

    concise_prompt = """
    Explain the key differences between quantum and classical computing,
    focusing on qubits, superposition, and quantum gates.
    """

    print("\nLong Prompt:")
    print(long_prompt)

    long_response = get_ai_response(long_prompt)

    print("\nAI Response (Long Prompt):")
    print(long_response)

    print("\n" + "-" * 50)

    print("\nCondensed Prompt:")
    print(concise_prompt)

    concise_response = get_ai_response(concise_prompt)

    print("\nAI Response (Condensed Prompt):")
    print(concise_response)

    print("\nReflection:")
    print("- The shorter prompt generates a more focused response.")
    print("- Token usage is reduced.")
    print("- Core concepts are still retained.")
    print("- Concise prompts can improve efficiency and clarity.")


def main():
    print("\nAI RESPONSE MODIFICATION AND OPTIMIZATION PROJECT")

    bias_mitigation_activity()
    token_limit_activity()

    print("\nProject Completed Successfully!")


if __name__ == "__main__":
    main()
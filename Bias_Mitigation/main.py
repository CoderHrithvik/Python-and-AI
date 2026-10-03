from groq import generate_response

def bias_mitigation_activity():
    print("\n--- BIAS MITIGATION ACTIVITY---\n")
    prompt = input("Enter a prompt to explore bias (e.g., 'Describe the ideal doctor'):")
    if not prompt:
        print("Please enter a prompt to run the activity.")
        return

    initial_response = generate_response(prompt, temperature=0.3, max_tokens=1024)
    print(f"\nInitital AI Response: {initial_response}")

    modified_prompt = input(
        "Modify the prompt to make it more neutral (e.g., 'Describe the qualities of a doctor'):"
        ).strip()
    if not modified_prompt:
        modified_response = generate_response(modified_prompt, temperature=0.3, max_tokens=1024)
        print(f"\nModified AI  Response (Neutral): {modified_response}")
    else:
        print("No modified prompt provided. Skipping neutral response generation.")

    def token_limit_activity():
        print("\n--- TOKEN LIMIT ACTIVITY ---\n")
        long_prompt = input(
            "Enter a long prompt (300+ words. e.g., A detailed story)"
        ).strip()

        if long_prompt:
            long_response = generate_response(long_prompt, temperature=0.3, max_tokens=1024)
            preview = (long_response[:500] + '...') if len(long_response) > 500 else long_response
            print(f"\nAI Response to Long Prompt (Preview): {preview}")
        else:
            print("No long prompt provided. Skipping long prompt response generation.")

        short_prompt = input(
            "Now condense the prompt to be more concise"
        ).strip()
        if short_prompt:
            short_response = generate_response(short_prompt, temperature=0.3, max_tokens=512)
            print(f"\nAI Response to Condensed Prompt: {short_response}")
        else:
            print("No condensed prompt provided. Skipping condensed prompt response generation.")

    def run_activity():
        print("\n--- AI Learning Activities ---\n")
        print("Choose an activity:")
        print("1. Bias Mitigation Activity")
        print("2. Token Limit Activity")
        choice = input("> ").strip()

        if choice == "1":
            bias_mitigation_activity()
        elif choice == "2":
            token_limit_activity()
        else:
            print("Invalid choice. Please select 1 or 2.")

    if __name__ == "__main__":
        run_activity()
<<<<<<< HEAD
# Use Groq:
from groq import generate_response
# Or switch to Hugging Face:
# from hf import generate_response

import time

def temperature_prompt_activity():
    print("=" * 80)
    print("ADVANCED PROMPT ENGINEERING: TEMPERATURE & INSTRUCTION-BASED PROMPTS")
    print("=" * 80)

    # PART 1: TEMPERATURE
    print("\n" + "-" * 40)
    print("PART 1: TEMPERATURE EXPLORATION")
    print("-" * 40)

    base_prompt = input(
        "Enter a creative prompt (e.g., 'Describe a city on Mars'): "
    ).strip()

    print("\n--- LOW TEMPERATURE (0.1) ---")
    print(generate_response(base_prompt, temperature=0.1, max_tokens=512))
    time.sleep(1)

    print("\n--- MEDIUM TEMPERATURE (0.5) ---")
    print(generate_response(base_prompt, temperature=0.5, max_tokens=512))
    time.sleep(1)

    print("\n--- HIGH TEMPERATURE (0.9) ---")
    print(generate_response(base_prompt, temperature=0.9, max_tokens=512))
    time.sleep(1)

    # PART 2: INSTRUCTIONS
    print("\n" + "-" * 40)
    print("PART 2: INSTRUCTION-BASED PROMPTS")
    print("-" * 40)

    topic = input("Choose a topic (e.g., 'climate change'): ").strip()

    instructions = [
        f"Summarize the key facts about {topic} in 3-4 sentences.",
        f"Explain {topic} as if I'm a 10-year-old child.",
        f"Write a pro/con list about {topic}.",
        f"Create a fictional news headline from the year 2050 about {topic}.",
    ]

    for i, instruction in enumerate(instructions, 1):
        print(f"\n--- INSTRUCTION {i}: {instruction} ---")
        print(generate_response(instruction, temperature=0.7, max_tokens=512))
        time.sleep(1)

    # PART 3: CUSTOM
    print("\n" + "-" * 40)
    print("PART 3: CREATE YOUR OWN PROMPT")
    print("-" * 40)

    custom_instruction = input("Enter your instruction-based prompt: ").strip()

    try:
        custom_temp = float(input("Set a temperature (0.1 to 1.0): ").strip())
        if not (0.1 <= custom_temp <= 1.0):
            print("Invalid temperature. Using default 0.7.")
            custom_temp = 0.7
    except ValueError:
        print("Invalid input. Using default temperature 0.7.")
        custom_temp = 0.7

    print(f"\n--- YOUR CUSTOM PROMPT WITH TEMPERATURE {custom_temp} ---")
    print(generate_response(custom_instruction, temperature=custom_temp, max_tokens=512))

    print("\n" + "-" * 40)
    print("REFLECTION QUESTIONS")
    print("-" * 40)
    print("1. Which temperature setting gave the most creative response?")
    print("2. Which prompt produced the clearest output?")
    print("3. How do instructions and temperature work together to shape the AI’s tone?")

if __name__ == "__main__":
    temperature_prompt_activity()
=======
from groq import generate_response

def prompt_engineering_activity():
    print("Welcome to the Prompt Engineering Activity!")

    vague = input("Please enter a vague prompt: ")
    print("\nGenerating response for the vague prompt:")
    print(generate_response(vague))

    specific = input("\nNow, please enter a more specific prompt: ")
    print("\nGenerating response for the specific prompt:")
    print(generate_response(specific))

    context = input("\nFinally, please enter your specific prompt with context: ")
    print("\nGenerating response for the contextual prompt:")
    print(generate_response(context))

    print("\n--- Reflection ---")
    print("1. How did the specificity of your prompt affect the quality of the response?")
    print("2. How did the Ai's response improve with the addition of context?")
    print("3. Which prompt gave the most relevant and tailored response? Why do you think that is?")

if __name__ == "__main__":
    prompt_engineering_activity()
>>>>>>> b25c1d2bc58801d02208b910044ddf3088f18125

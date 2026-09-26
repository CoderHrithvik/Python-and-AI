from groq import generate_response

def reinforcement_learning_activity():
    print("\n--- REINFORCEMENT LEARNING ACTIVITY ---\n")
    prompt = input("Enter a prompt for the Ai model (eg. describe the lion): ").strip()
    if not prompt:
        print("No prompt provided. Exiting activity. Enter a prompt to run the activity.")
        return

    initial_response = generate_response(prompt, temperature=0.3, max_tokens=1024)
    print(f"\nInitial Response from the model: {initial_response}\n")

    try:
        rating = int(input("Rate the response on a scale of 1 to 5 (1=poor, 5=excellent): ").strip())
        if rating < 1 or rating > 5:
            print("Invalid rating. Using 3.")
            rating = 3
    except ValueError:
        print("Invalid input. Using 3.")
        rating = 3

    feedback = input("Provide feedback for the model's improvement: ").strip()
    improved_response = f"{initial_response} (Improved with your feedback: {feedback})"
    print(f"\nImproved Response from the model: {improved_response}\n")

    print("\nReflection")
    print("1. How did the model's response change after your feedback?")
    print("2. What did you learn about reinforcement learning to help AI with its performance over time?")

def role_based_prompting_activity():
    print("\n--- ROLE-BASED PROMPTING ACTIVITY ---\n")
    category = input("Enter a category for the prompt (e.g., 'Science', 'History', 'Technology'): ").strip()
    item = input("Enter a specific {category} topic (e.g., 'Quantum Physics', 'World War II', 'Artificial Intelligence'): ").strip()

    if not category or not item:
        print("No category or item provided. Exiting activity. Enter both to run the activity.")
        return

    teacher_prompt = f"Imagine you are a teacher explaining {item}. Provide a detailed explanation suitable for students."
    expert_prompt = f"Imagine you are an expert in {category}. Explain {item} with in-depth knowledge and insights."

    teacher_response = generate_response(teacher_prompt, temperature=0.3, max_tokens=1024)
    expert_response = generate_response(expert_prompt, temperature=0.3, max_tokens=1024)

    print(f"\n---Teacher's Perspective---\n{teacher_response}\n")
    print(f"\n---Expert's Perspective---\n{expert_response}\n")

    print("\nReflection")
    print("1. How did the responses differ between the teacher and expert perspectives?")
    print("2. What did you learn about role-based prompting and its impact on AI responses?")

    def run_activity():
        print("\n--- AI Learning Activities ---\n")
        print("Choose an activity:")
        print("1. Reinforcement Learning Activity")
        print("2. Role-Based Prompting Activity")
        choice = input("> ").strip()

        if choice == "1":
            reinforcement_learning_activity()
        elif choice == "2":
            role_based_prompting_activity()
        else:
            print("Invalid choice. Please select 1 or 2.")
    
    if __name__ == "__main__":
        run_activity()
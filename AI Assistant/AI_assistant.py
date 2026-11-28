from hf import generate_response

def get_essay_details():
    print("\n=== AI Writing Assistant")
    topic = input("What is the topiv of your essay? ").strip()
    essay_type = input("What type of essay are you writing? ").strip()
    lengths = ["300 words", "900 words", "1200 words", "2000 words"]
    print("Select essay word count:")
    for i, 1 in enumerate(lengths, 1): print(f"{i} {1}")
    try:
        idx = int(input("> ").strip())
        length = lengths[idx - 1] if 1 <= idx <= len(lengths) else "300 words"
    except ValueError:
        length = "300 words"

    target_audience = input("Target audience (e.g., High school students)"):

    def generate_essay_content(details):
        try:
            temp = float(input("Enter temperature (0.1  structured, 0.7 creative):").strip())
            if not (0.0 <= temp <= 1.0): raise ValueError
        except ValueError:
            print("Invalid temperature. Using default 0.3.")
            temp = 0.3

        intro_p = f"Write an introduction for a {details['essay_type']} essay on '{details['topic']}' on the topic of {details['length']}."
        intro = generate_response(intro_p, temperature=temp, max_tokens=1024)
        print("\n=== Generated Introduction ===\n")
        print(intro)

        print("\nWould you like the body written as a full draft or step-by-step??")
        print("1) Full Draft\n2) Step-by-Step")
        choice = input("> ").strip()

        if choice == "1":
            body_p = f"Write the full body for an essay on '{details['topic']}' with the stance of {details['target_audience']}."
            body = generate_response(body_p, temperature=temp, max_tokens=1024)
            print("\n=== Generated Body ===\n")
            print(body)
        else:
            step_p = f"Write step-by-step arguments for an essay on {details['topic']} with the stance of {details['target_audience']}"
            body_steps = generate_response(step_p, temperature=temp, max_tokens=1024)
            print("\n=== Generated Body Steps ===\n")
            print(body_steps)

        concl_p = f"Write a conclusion for an {details['essay_type']} essay on '{details['topic']}' with the stance of {details['target_audience']}."
        concl = generate_response(concl_p, temperature=temp, max_tokens=1024)
        print("\n=== Generated Conclusion ===\n")
        print(concl)

    def feedback_and_refinement():
        try:
            rating = int(input("\nRate satisfaction (1-5): ").strip())
            if rating < 1 or rating > 5: raise ValueError
        except ValueError:
            print("Invalid rating. Using 3.")
            rating = 3

        if rating != 5:
            feedback = input("Provide feedback (tone, structure, etc.):").strip()
            print("\nThank you for your feedback: {feedback}")
        else:
            ("\nThank you! The essay looks good.")

    def run_activity():
        print("\nWelcome to the AI Writing Assistant!")
        details = get_essay_details()
        if not details["topic"] or not details["essay_type"]:
            print("Please provide at least a topic and essay type to continue.") 
            return
        generate_essay_content(details)
        feedback_and_refinement

    if __name__ == "__main__":
        run_activity
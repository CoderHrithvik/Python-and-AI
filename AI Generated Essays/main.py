from groq import generate_response

def get_essay_details():

    print("\n=== AI Writing Assistant ===\n")

    topic = input(
        "What is the topic of your essay? "
    ).strip()

    essay_type = input(
        "What type of essay are you writing? "
        "(Argumentative/Expository/Descriptive/Persuasive/Analytical): "
    ).strip()

    print("\nSelect the desired essay word count:")
    print("1) 300 words")
    print("2) 900 words")
    print("3) 1200 words")
    print("4) 2000 words")

    word_count_choice = input(
        "Enter choice (1-4): "
    ).strip()

    length_map = {
        "1": "300",
        "2": "900",
        "3": "1200",
        "4": "2000"
    }

    length = length_map.get(
        word_count_choice,
        "300"
    )

    target_audience = input(
        "Who is the target audience? "
        "(e.g., High school students): "
    ).strip()

    specific_points = input(
        "Any specific points that must be included? "
    ).strip()

    stance = input(
        "What is your stance? (For/Against/Neutral): "
    ).strip()

    references = input(
        "Any sources/quotes/references to include? "
    ).strip()

    writing_style = input(
        "Preferred writing style? "
        "(Formal/Conversational/Academic/Creative): "
    ).strip()

    outline_needed = input(
        "Would you like an outline first? (Yes/No): "
    ).strip().lower()

    return {
        "topic": topic,
        "essay_type": essay_type,
        "length": length,
        "target_audience": target_audience,
        "specific_points": specific_points,
        "stance": stance,
        "references": references,
        "writing_style": writing_style,
        "outline_needed": outline_needed
    }


def generate_essay_content(details):

    try:
        temperature = float(
            input(
                "\nEnter temperature "
                "(0.2 structured, 0.7 creative): "
            ).strip()
        )

        if not (0.0 <= temperature <= 1.0):
            raise ValueError

    except ValueError:
        print("Invalid temperature. Using 0.3.")
        temperature = 0.3

    if details["outline_needed"] in ("yes", "y"):

        outline_prompt = (
            f"Create a clear outline for a "
            f"{details['essay_type']} essay on "
            f"'{details['topic']}' "
            f"({details['length']} words). "

            f"Stance: {details['stance']}. "
            f"Audience: {details['target_audience']}. "
            f"Style: {details['writing_style']}. "

            f"Must include: "
            f"{details['specific_points']}. "

            f"References: "
            f"{details['references']}."
        )

        outline = generate_response(
            outline_prompt,
            temperature=temperature,
            max_tokens=1024
        )

        print("\n=== Suggested Outline ===\n")
        print(outline)

    intro_prompt = (
        f"Write an introduction for a "
        f"{details['essay_type']} essay on "
        f"'{details['topic']}' "
        f"({details['length']} words). "

        f"Stance: {details['stance']}. "
        f"Audience: {details['target_audience']}. "
        f"Style: {details['writing_style']}. "

        f"Must include: "
        f"{details['specific_points']}. "

        f"References: "
        f"{details['references']}."
    )

    introduction = generate_response(
        intro_prompt,
        temperature=temperature,
        max_tokens=1024
    )

    print("\n=== Generated Introduction ===\n")
    print(introduction)


    print("\nWould you like the body step-by-step or a full draft?")
    print("1) Step-by-step")
    print("2) Full draft")

    body_choice = input("> ").strip()

    if body_choice == "2":

        body_prompt = (
            f"Write the full body of a "
            f"{details['essay_type']} essay on "
            f"'{details['topic']}' "
            f"({details['length']} words). "

            f"Stance: {details['stance']}. "
            f"Audience: {details['target_audience']}. "
            f"Style: {details['writing_style']}. "

            f"Include these points: "
            f"{details['specific_points']}. "

            f"Use or mention references if provided: "
            f"{details['references']}."
        )

        body = generate_response(
            body_prompt,
            temperature=temperature,
            max_tokens=1024
        )

        print("\n=== Generated Full Body ===\n")
        print(body)

    else:

        step_prompt = (
            f"Write step-by-step arguments for a "
            f"{details['essay_type']} essay on "
            f"'{details['topic']}'. "

            f"Stance: {details['stance']}. "
            f"Audience: {details['target_audience']}. "
            f"Style: {details['writing_style']}. "

            f"Include: "
            f"{details['specific_points']}. "

            f"Provide evidence and reasoning for each step."
        )

        body_steps = generate_response(
            step_prompt,
            temperature=temperature,
            max_tokens=1024
        )

        print("\n=== Generated Step-by-Step Body ===\n")
        print(body_steps)

    # --------------------------------
    # CONCLUSION
    # --------------------------------

    conclusion_prompt = (
        f"Write a conclusion for a "
        f"{details['essay_type']} essay on "
        f"'{details['topic']}'. "

        f"Stance: {details['stance']}. "
        f"Audience: {details['target_audience']}. "
        f"Style: {details['writing_style']}."
    )

    conclusion = generate_response(
        conclusion_prompt,
        temperature=temperature,
        max_tokens=1024
    )

    print("\n=== Generated Conclusion ===\n")
    print(conclusion)


def feedback_and_refinement():

    rating = input(
        "\nHow satisfied are you? (1-5): "
    ).strip()

    if rating != "5":

        feedback = input(
            "Provide feedback "
            "(tone, structure, etc.): "
        ).strip()

        print(
            f"\nThank you for your feedback! "
            f"We will refine based on: {feedback}"
        )

    else:

        print(
            "\nThank you! The essay looks good."
        )


def run_activity():

    print("\nWelcome to the AI Writing Assistant!")

    details = get_essay_details()

    if not details["topic"] or not details["essay_type"]:

        print(
            "Please provide at least a topic "
            "and essay type to continue."
        )

        return

    generate_essay_content(details)

    feedback_and_refinement()


if __name__ == "__main__":
    run_activity()
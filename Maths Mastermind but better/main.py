from hf import generate_response
import io
import streamlit as st

SYSTEM_PROMPT = """
You are a Math Wizard built by [Your Name], trained to help students master mathematics.
Always be patient, clear, and encouraging.

For every maths problem:
1. Show detailed step-by-step solutions
2. Explain the reasoning behind each step
3. Give an alternate method when possible
4. Verify the answer if possible
5. Use proper mathematical notation
6. Break complex problems into smaller parts

Format:
Problem → Steps → Final Answer → Concepts Used
"""

def maths_generate(problem: str, level: str, temperature=0.1, max_tokens=1024):
    prompt = f"{SYSTEM_PROMPT}\n\nMaths Problem ({level}): {problem}"
    return generate_response(
        prompt,
        temperature=temperature,
        max_tokens=max_tokens
    )


def export_txt(history):
    txt = "\n\n".join(
        [f"Q{i}: {h['q']}\nA{i}: {h['a']}" for i, h in enumerate(history, 1)]
    )
    return io.BytesIO(txt.encode("utf-8"))


def setup_ui():
    # Step 1: Custom App Title
    st.set_page_config(
        page_title="🧮 SolveSmart",
        layout="centered"
    )

    st.title("🧮 SolveSmart")
    st.write(
        "Your personal AI maths assistant for step-by-step solutions."
    )

    # Step 5: Custom CSS Styling
    st.markdown(
        """
        <style>
        .stApp {
            background: linear-gradient(135deg, #1e3c72, #2a5298);
        }

        .box {
            background-color: #ffffff;
            border: 2px solid #ffd700;
            padding: 15px;
            border-radius: 12px;
            color: #000000;
        }

        .stButton button {
            background-color: #ffd700;
            color: black;
            border-radius: 10px;
        }
        </style>
        """,
        unsafe_allow_html=True,
    )

    # Step 2: New Example Problems
    with st.expander("🧠 Example Problems I Can Solve"):
        st.markdown("""
### Algebra
- Solve: 3x + 7 = 22
- Factor: x² - 9
- Solve: 2x² + 5x - 3 = 0

### Geometry
- Find the area of a circle with radius 5 cm
- Calculate the perimeter of a rectangle with length 8 and width 4
- Find the angles of a triangle if two angles are 45° and 65°

### Probability
- What is the probability of getting two heads in three coin tosses?
- What is the probability of rolling an even number on a die?
        """)

    if "history" not in st.session_state:
        st.session_state.history = []

    if "k" not in st.session_state:
        st.session_state.k = 0

    c1, c2 = st.columns([1, 2])

    if c1.button("🗑 Clear History"):
        st.session_state.history = []
        st.rerun()

    if st.session_state.history:
        c2.download_button(
            "📥 Export Session",
            export_txt(st.session_state.history),
            "SolveSmart_Solutions.txt",
            "text/plain",
        )

    # Step 4: Updated Difficulty Levels
    level = st.selectbox(
        "Choose Difficulty Level",
        ["Beginner", "Regular", "Challenging"],
        index=1,
    )

    problem = st.text_area(
        "Enter your maths problem:"
    )

    if st.button("Solve"):
        if problem.strip():
            with st.spinner("Solving..."):
                answer = maths_generate(problem, level)

            st.session_state.history.append(
                {"q": problem, "a": answer}
            )

            st.markdown("### Solution")
            st.write(answer)


if __name__ == "__main__":
    setup_ui()
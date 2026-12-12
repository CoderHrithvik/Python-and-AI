import streamlit as st
import io
from PIL import Image

# ==============================
# CHOOSE YOUR AI PROVIDER
# ==============================

# Groq:
from groq import generate_response

# Hugging Face alternative:
# from hf import generate_response

# ==============================
# TUTOR PROMPTS
# ==============================

TUTOR = """
You are a friendly and helpful AI tutor.

Explain concepts clearly and accurately.
Adapt your explanation to the requested learning style.
"""

STYLES = {
    "Simple": (
        "Explain the topic simply using clear language "
        "appropriate for a beginner."
    ),
    "Detailed": (
        "Provide a detailed explanation with examples "
        "and useful context."
    ),
    "Quiz me": (
        "Do not immediately give the full answer. "
        "First provide a helpful hint and then ask a "
        "single question that checks understanding."
    )
}


def build_tutor(subject, style):
    return f"{TUTOR} The subject is {subject}. {STYLES[style]}"


# ==============================
# MAIN USER INTERFACE
# ==============================

def setup_ui():

    st.set_page_config(
        page_title="AI Teaching Assistant",
        page_icon="🤖",
        layout="centered"
    )

    st.title("🤖 AI Teaching Assistant")

    st.write(
        "Upload a photo, choose a subject and a teaching "
        "style, and get an AI explanation."
    )

    # ==============================
    # SESSION STATE
    # ==============================

    if "history" not in st.session_state:
        st.session_state.history = []

    # ==============================
    # TOP BUTTONS
    # ==============================

    col_clear, col_export = st.columns([1, 2])

    with col_clear:

        if st.button(
            "🧹 Clear History",
            use_container_width=True
        ):

            st.session_state.history = []
            st.rerun()

    with col_export:

        if st.session_state.history:

            export_text = ""

            for idx, item in enumerate(
                st.session_state.history,
                start=1
            ):

                export_text += (
                    f"Entry {idx}\n"
                    f"Subject: {item['subject']}\n"
                    f"Style: {item['style']}\n\n"
                    f"{item['answer']}\n\n"
                    f"{'-' * 50}\n\n"
                )

            bio = io.BytesIO(
                export_text.encode("utf-8")
            )

            st.download_button(
                label="📥 Export History",
                data=bio,
                file_name="AI_Teaching_Assistant_History.txt",
                mime="text/plain",
                use_container_width=True
            )

    st.divider()

    # ==============================
    # INPUTS
    # ==============================

    uploaded_file = st.file_uploader(
        "Upload a photo",
        type=["png", "jpg", "jpeg"]
    )

    subject = st.text_input(
        "Subject",
        placeholder="Example: Biology"
    )

    style = st.selectbox(
        "Teaching Style",
        list(STYLES.keys())
    )

    length_choice = st.select_slider(
        "Answer Length",
        options=["Short", "Medium", "Long"],
        value="Medium"
    )

    token_map = {
        "Short": 300,
        "Medium": 700,
        "Long": 1000
    }

    max_tokens = token_map[length_choice]

    # ==============================
    # GENERATE BUTTON
    # ==============================

    if st.button(
        "Generate Explanation",
        use_container_width=True
    ):

        if uploaded_file and subject:

            image = Image.open(uploaded_file)

            thumbnail = image.copy()
            thumbnail.thumbnail((120, 120))

            tutor_prompt = build_tutor(
                subject,
                style
            )

            prompt = (
                f"{tutor_prompt}\n\n"
                f"Explain the uploaded image in relation "
                f"to the subject '{subject}'."
            )

            with st.spinner(
                "Generating explanation..."
            ):

                response = generate_response(
                    prompt,
                    temperature=0.3,
                    max_tokens=max_tokens
                )

            st.session_state.history.append(
                {
                    "thumbnail": thumbnail,
                    "subject": subject,
                    "style": style,
                    "answer": response
                }
            )

            st.rerun()

        else:

            st.warning(
                "⚠️ Please upload a photo and enter a subject."
            )

    # ==============================
    # HISTORY
    # ==============================

    st.markdown("## History")

    if not st.session_state.history:

        st.info("No explanations yet.")

    else:

        for idx, item in enumerate(
            st.session_state.history,
            start=1
        ):

            col1, col2 = st.columns(
                [1, 4]
            )

            with col1:

                st.image(
                    item["thumbnail"],
                    width=120
                )

            with col2:

                st.markdown(
                    f"### Explanation {idx}"
                )

                st.markdown(
                    f"**Subject:** {item['subject']}"
                )

                st.markdown(
                    f"**Style:** {item['style']}"
                )

                st.write(
                    item["answer"]
                )

            st.divider()


# ==============================
# START PROGRAM
# ==============================

def main():
    setup_ui()


if __name__ == "__main__":
    main()
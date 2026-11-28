import streamlit as st
import io

# ==============================
# CHOOSE YOUR AI PROVIDER
# ==============================

# Groq:
from groq import generate_response

# Hugging Face alternative:
# from hf import generate_response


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
        "Ask me anything about various subjects, "
        "and I'll provide an insightful answer."
    )

    # Create conversation history
    if "history" not in st.session_state:
        st.session_state.history = []

    # ==============================
    # BUTTONS
    # ==============================

    col_clear, col_export = st.columns([1, 2])

    with col_clear:

        if st.button(
            "🧹 Clear Conversation",
            use_container_width=True
        ):

            st.session_state.history = []

            st.rerun()

    with col_export:

        if st.session_state.history:

            export_text = ""

            for idx, qa in enumerate(
                st.session_state.history,
                start=1
            ):

                export_text += (
                    f"Q{idx}: {qa['question']}\n"
                )

                export_text += (
                    f"A{idx}: {qa['answer']}\n\n"
                )

            bio = io.BytesIO(
                export_text.encode("utf-8")
            )

            st.download_button(
                label="📥 Export Chat History",
                data=bio,
                file_name=(
                    "AI_Teaching_Assistant_"
                    "Conversation.txt"
                ),
                mime="text/plain",
                use_container_width=True
            )

    # ==============================
    # QUESTION INPUT
    # ==============================

    user_input = st.text_input(
        "Enter your question here:",
        placeholder="Example: What is photosynthesis?"
    )

    # ==============================
    # ASK BUTTON
    # ==============================

    if st.button(
        "Ask",
        use_container_width=True
    ):

        if user_input.strip():

            with st.spinner(
                "Generating AI response..."
            ):

                response = generate_response(
                    user_input.strip(),
                    temperature=0.3,
                    max_tokens=512
                )

            st.session_state.history.append(
                {
                    "question": user_input.strip(),
                    "answer": response
                }
            )

            st.rerun()

        else:

            st.warning(
                "⚠️ Please enter a question before "
                "clicking Ask."
            )

    # ==============================
    # CONVERSATION HISTORY
    # ==============================

    st.markdown("### Conversation History")

    st.markdown(
        """
        <style>

        .history-box {
            max-height: 400px;
            overflow-y: auto;
            border: 1px solid #ddd;
            padding: 12px;
            background-color: #f9f9f9;
            border-radius: 6px;
            font-family: 'Segoe UI',
                         Tahoma,
                         Geneva,
                         Verdana,
                         sans-serif;
        }

        .question {
            font-weight: 600;
            color: #0a6ebd;
            margin-top: 12px;
            margin-bottom: 4px;
        }

        .answer {
            margin-bottom: 16px;
            white-space: pre-wrap;
            color: #333;
        }

        </style>
        """,
        unsafe_allow_html=True
    )

    history_html = '<div class="history-box">'

    for idx, qa in enumerate(
        st.session_state.history,
        start=1
    ):

        history_html += (
            f'<div class="question">'
            f'Q{idx}: {qa["question"]}'
            f'</div>'
        )

        history_html += (
            f'<div class="answer">'
            f'A{idx}: {qa["answer"]}'
            f'</div>'
        )

    history_html += "</div>"

    st.markdown(
        history_html,
        unsafe_allow_html=True
    )


# ==============================
# START PROGRAM
# ==============================

def main():
    setup_ui()


if __name__ == "__main__":
    main()
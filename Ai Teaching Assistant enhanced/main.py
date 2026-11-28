import streamlit as st
import io

# Choose ONE AI provider.
# Use Groq:
from groq import generate_response

# Or use Hugging Face instead:
# from hf import generate_response


def role_prompt(role: str, question: str) -> str:
    """
    Creates a different prompt depending on the selected AI role.
    """

    if role == "Teacher":
        return f"""
You are a helpful school teacher.

Explain the answer clearly using simple language.
Break difficult ideas into smaller steps.
Give 3-5 useful bullet points.
Include a simple example when appropriate.

Question:
{question}
"""

    elif role == "Expert":
        return f"""
You are an expert in the subject being discussed.

Give a detailed and accurate explanation.
Use appropriate technical vocabulary.
Explain important concepts and provide examples.
Make the answer logically organised.

Question:
{question}
"""

    else:
        return f"""
You are a friendly AI learning helper.

Answer in a warm and encouraging way.
Use simple language.
Keep the explanation reasonably short.
Give a short example if useful.

Question:
{question}
"""


def setup_ui():

    # Page settings
    st.set_page_config(
        page_title="Enhanced AI Teaching Assistant",
        page_icon="🤖",
        layout="centered"
    )

    # Title
    st.title("🤖 Enhanced AI Teaching Assistant")

    st.write(
        "Ask questions and receive AI responses tailored "
        "to different teaching roles."
    )

    st.write(
        "Your conversation history is saved while this "
        "Streamlit session is running."
    )

    # Create conversation history if it does not exist
    if "conversation" not in st.session_state:
        st.session_state.conversation = []

    # AI role selector
    role = st.selectbox(
        "Select AI Role",
        [
            "Teacher",
            "Expert",
            "Friendly Helper"
        ]
    )

    # Question box
    user_input = st.text_input(
        "Enter your question here:",
        placeholder="Example: What is photosynthesis?"
    )

    # Buttons
    col1, col2 = st.columns(2)

    with col1:
        ask = st.button(
            "Ask",
            use_container_width=True
        )

    with col2:
        clear = st.button(
            "Clear Conversation",
            use_container_width=True
        )

    # Ask button
    if ask:

        if user_input.strip():

            question = user_input.strip()

            # Create role-specific prompt
            prompt = role_prompt(
                role,
                question
            )

            # Generate AI response
            with st.spinner("Generating response..."):

                answer = generate_response(
                    prompt,
                    temperature=0.3,
                    max_tokens=1024
                )

            # Save conversation
            st.session_state.conversation.append(
                {
                    "role": role,
                    "question": question,
                    "answer": answer
                }
            )

            # Refresh page
            st.rerun()

        else:
            st.warning(
                "⚠️ Please enter a question before clicking Ask."
            )

    # Clear button
    if clear:

        st.session_state.conversation = []

        st.rerun()

    # Conversation history
    if st.session_state.conversation:

        st.markdown("## Conversation History")

        # Create downloadable text
        export_text = ""

        for i, chat in enumerate(
            st.session_state.conversation,
            1
        ):

            export_text += (
                f"Q{i} ({chat['role']}): "
                f"{chat['question']}\n"
            )

            export_text += (
                f"A{i}: "
                f"{chat['answer']}\n\n"
            )

        # Download button
        st.download_button(
            label="📄 Export Chat History",
            data=io.BytesIO(
                export_text.encode("utf-8")
            ),
            file_name=(
                "Enhanced_AI_Teaching_Assistant_"
                "Conversation.txt"
            ),
            mime="text/plain"
        )

        st.markdown("---")

        # Display conversations
        for i, chat in enumerate(
            st.session_state.conversation,
            1
        ):

            st.markdown(
                f"### Question {i}"
            )

            st.markdown(
                f"**You:** {chat['question']}"
            )

            st.markdown(
                f"**AI ({chat['role']}):**"
            )

            st.write(chat["answer"])

            st.markdown("---")


def main():
    setup_ui()


if __name__ == "__main__":
    main()
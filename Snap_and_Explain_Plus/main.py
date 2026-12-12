# main.py (Streamlit): Snap & Explain Plus (ACP starter)
# This is your class app, already working. Finish the 4 TODOs to add the new features.
# The AI calls live in groq_vision.py
import streamlit as st

from groq_vision import TUTOR, explain_image, is_safe

# TODO 2: add a third style, "Quiz me": one hint, then one question to check understanding
STYLES = {
    "Step by step": "Explain it step by step, with numbered steps.",
    "Explain like I'm 10": "Explain it in very simple words, as if to a 10-year-old, with one everyday example.",
}


def build_tutor(subject, style):
    # TODO 1: return TUTOR plus the subject and the chosen style, for example:
    #         f"{TUTOR} The subject is {subject}. {STYLES[style]}"
    return TUTOR


def main():
    st.set_page_config(page_title="Snap & Explain Plus", layout="centered")
    st.title("📸 Snap & Explain Plus")
    st.info("Choose a subject and a style, upload a photo and ask a question. Your answers are saved below.")

    st.session_state.setdefault("history", [])

    with st.form("explain_form"):
        subject = st.selectbox("Subject", ["Maths", "Science", "English", "General"])
        style = st.radio("How should the AI answer?", list(STYLES), horizontal=True)
        # TODO 3: add an "Answer length" st.select_slider (Short, Medium, Long) and turn it into
        #         max_tokens (300, 700, 1000) below
        max_tokens = 700
        photo = st.file_uploader("Upload a photo (homework, diagram or object)", type=["png", "jpg", "jpeg"])
        question = st.text_area("Your question", height=100, placeholder="Example: Solve this step by step.")
        submit = st.form_submit_button("Explain")

    if submit:
        question = question.strip()
        if photo is None:
            st.warning("⚠️ Please upload a photo first.")
        elif not question:
            st.warning("⚠️ Please type a question about your photo.")
        else:
            ok, reason = is_safe(question)
            if not ok:
                st.error(f"⚠️ Question blocked by the safety check ({reason}).")
            else:
                with st.spinner("Looking at your photo..."):
                    answer, err = explain_image(photo.getvalue(), question,
                                                tutor=build_tutor(subject, style), max_tokens=max_tokens)
                if err:
                    st.error(err)
                else:
                    st.session_state.history.append({"subject": subject, "style": style,
                                                     "question": question, "answer": answer})

    if st.session_state.history:
        # TODO 4: save a small copy of each photo (a thumbnail) in the history and show it next to
        #         each answer with st.columns; add a "🗑️ Clear History" button that empties the list
        st.markdown("### Answers")
        for item in reversed(st.session_state.history):
            st.markdown(f"**You ({item['subject']}, {item['style']}):** {item['question']}")
            st.markdown(item["answer"])
            st.divider()

        text = "\n\n".join(f"[{h['subject']} | {h['style']}]\nQ: {h['question']}\nA: {h['answer']}"
                           for h in st.session_state.history)
        st.download_button("📥 Download Answers", text, "snap_and_explain_answers.txt", "text/plain")


if __name__ == "__main__":
    main()

import io
import streamlit as st
from groq import generate_response
from groq_vision import explain_image, is_safe

# -----------------------------
# Math Mastermind system prompt
# -----------------------------
MATH_SYSTEM = """You are a Math Mastermind.
Solve with clear step-by-step reasoning, correct notation, and a final answer.
Verify when possible; mention an alternative method briefly if relevant."""
# -----------------------------
# TODO 2: Restyled cards
# -----------------------------
CHAT_CSS = """
<style>
.wrap {
    max-height: 650px;
    overflow-y: auto;
    padding-right: 6px;
}
.card {
    border: 2px solid #e6e6e6;
    background: #f9f9f9;
    border-radius: 10px;
    padding: 18px 18px;
    margin: 10px 0;
    box-shadow: 0 1px 2px rgba(0,0,0,0.04);
}
.q {
    font-weight: 700;
    color: #2E7D32;
    margin-bottom: 8px;
}
.meta {
    display: inline-block;
    background: #FF9800;
    color: #fff;
    padding: 2px 8px;
    border-radius: 12px;
    font-size: 12px;
    margin-left: 8px;
}
.a {
    white-space: pre-wrap;
    color: #333;
    line-height: 1.5;
}
</style>
"""
# -----------------------------
# Export conversation
# -----------------------------
def export_txt(history):
    txt = "".join(
        [
            f"Q{i}: {h['question']}\n"
            f"A{i}: {h['answer']}\n\n"
            for i, h in enumerate(history, 1)
        ]
    )

    bio = io.BytesIO(txt.encode("utf-8"))
    bio.seek(0)
    return bio
# -----------------------------
# AI Teaching Assistant
# -----------------------------
def teaching_answer(q: str) -> str:
    return generate_response(
        q,
        temperature=0.3,
        max_tokens=1024
    )
# -----------------------------
# Math Mastermind
# -----------------------------
def math_answer(q: str, level: str) -> str:
    prompt = (
        f"{MATH_SYSTEM}\n\n"
        f"Difficulty: {level}\n"
        f"Math Problem: {q}"
    )
    return generate_response(
        prompt,
        temperature=0.1,
        max_tokens=1024
    )
# =========================================================
# AI TEACHING ASSISTANT
# =========================================================
def run_ai_teaching_assistant():
    # TODO 1: Give the tool your own title
    st.title("🚀 Hrithvik's AI Teaching Assistant")
    st.session_state.setdefault("history_ata", [])
    c1, c2 = st.columns([1, 2])

    if c1.button("🧹 Clear", key="c_ata"):
        st.session_state.history_ata = []
        st.rerun()
    if st.session_state.history_ata:
        c2.download_button(
            "📄 Export",
            export_txt(st.session_state.history_ata),
            "AI_Teaching_Assistant_Conversation.txt",
            "text/plain"
        )
    # TODO 4: Friendlier label
    q = st.text_input(
        "Ask your doubt here:",
        key="q_ata",
        placeholder="Type your question..."
    )
    # TODO 4: Friendlier button
    if st.button("Get Answer", key="a_ata"):
        if not q.strip():
            st.warning("⚠️ Enter a question.")
        else:
            with st.spinner("Thinking..."):
                answer = teaching_answer(q.strip())

                # TODO 3:
                # Newest question goes to the top
                st.session_state.history_ata.insert(
                    0,
                    {
                        "question": q.strip(),
                        "answer": answer
                    }
                )
            st.rerun()

    if not st.session_state.history_ata:
        return

    st.markdown(CHAT_CSS, unsafe_allow_html=True)
    html = '<div class="wrap">'

    for i, qa in enumerate(st.session_state.history_ata, 1):
        html += (
            f'<div class="card">'
            f'<div class="q">Q{i}: {qa["question"]}</div>'
            f'<div class="a">{qa["answer"]}</div>'
            f'</div>'
        )
    html += "</div>"
    st.markdown(html, unsafe_allow_html=True)
# =========================================================
# MATH MASTERMIND
# =========================================================
def run_math_mastermind():
    st.title("🧮 Math Mastermind")
    st.session_state.setdefault("history_mm", [])
    st.session_state.setdefault("k_mm", 0)
    c1, c2 = st.columns([1, 2])

    if c1.button("🧹 Clear", key="c_mm"):
        st.session_state.history_mm = []
        st.rerun()

    if st.session_state.history_mm:
        c2.download_button(
            "📄 Export",
            export_txt(st.session_state.history_mm),
            "Math_Mastermind_Solutions.txt",
            "text/plain"
        )
    with st.form("mm_form", clear_on_submit=True):
        q = st.text_area(
            "Math problem:",
            height=100,
            key=f"mm_{st.session_state.k_mm}"
        )
        a, b = st.columns([3, 1])
        # TODO 4: Friendlier button
        go = a.form_submit_button(
            "Solve Now",
            width="stretch"
        )
        lvl = b.selectbox(
            "Level",
            ["Basic", "Intermediate", "Advanced"],
            index=1
        )
        if go:
            if not q.strip():
                st.warning("⚠️ Enter a problem.")
            else:
                with st.spinner("Solving..."):
                    ans = math_answer(q.strip(), lvl)
                # Newest solution goes to the top
                st.session_state.history_mm.insert(
                    0,
                    {
                        "question": q.strip(),
                        "answer": ans,
                        "difficulty": lvl
                    }
                )
                st.session_state.k_mm += 1
                st.rerun()
    if not st.session_state.history_mm:
        return
    st.markdown(CHAT_CSS, unsafe_allow_html=True)
    html = '<div class="wrap">'

    for i, qa in enumerate(st.session_state.history_mm, 1):
        html += (
            f'<div class="card">'
            f'<div class="q">'
            f'Q{i}: {qa["question"]}'
            f'<span class="meta">{qa["difficulty"]}</span>'
            f'</div>'
            f'<div class="a">{qa["answer"]}</div>'
            f'</div>'
        )
    html += "</div>"
    st.markdown(html, unsafe_allow_html=True)
# =========================================================
# SNAP & EXPLAIN
# =========================================================
def run_snap_and_explain():
    st.title("📸 Snap & Explain")
    st.session_state.setdefault("history_se", [])
    c1, c2 = st.columns([1, 2])

    if c1.button("🧹 Clear", key="c_se"):
        st.session_state.history_se = []
        st.rerun()
    if st.session_state.history_se:
        c2.download_button(
            "📄 Export",
            export_txt(st.session_state.history_se),
            "Snap_and_Explain_Answers.txt",
            "text/plain"
        )
    with st.form("se_form"):
        photo = st.file_uploader(
            "Upload a photo (homework, diagram or object):",
            type=["png", "jpg", "jpeg"]
        )
        q = st.text_area(
            "Your question:",
            height=100,
            placeholder="Example: Explain this step by step."
        )
        # TODO 4: Friendlier button
        go = st.form_submit_button(
            "Explain My Photo"
        )
    if go:
        if photo is None:
            st.warning("⚠️ Upload a photo first.")
        elif not q.strip():
            st.warning("⚠️ Type a question about your photo.")
        else:
            ok, reason = is_safe(q.strip())
            if not ok:
                st.error(
                    f"⚠️ Question blocked by the safety check "
                    f"({reason}). Ask about homework, a diagram or an object."
                )
            else:
                with st.spinner("Looking at your photo..."):

                    ans, err = explain_image(
                        photo.getvalue(),
                        q.strip()
                    )
                if err:
                    st.error(err)
                else:
                    st.session_state.history_se.insert(
                        0,
                        {
                            "question": q.strip(),
                            "answer": ans,
                            "photo": photo.getvalue()
                        }
                    )
                    st.rerun()

    if not st.session_state.history_se:
        return

    st.image(
        st.session_state.history_se[0]["photo"],
        caption="Latest photo",
        width=300
    )
    st.markdown(CHAT_CSS, unsafe_allow_html=True)
    html = '<div class="wrap">'
    for i, qa in enumerate(st.session_state.history_se, 1):
        html += (
            f'<div class="card">'
            f'<div class="q">Q{i}: {qa["question"]}</div>'
            f'<div class="a">{qa["answer"]}</div>'
            f'</div>'
        )
    html += "</div>"
    st.markdown(html, unsafe_allow_html=True)
# =========================================================
# MAIN APP
# =========================================================
def main():
    st.sidebar.title("🤖 Choose AI Feature")
    opt = st.sidebar.selectbox(
        "Feature",
        [
            "AI Teaching Assistant",
            "Math Mastermind",
            "Snap & Explain"
        ],
        label_visibility="collapsed"
    )
    if opt == "AI Teaching Assistant":
        run_ai_teaching_assistant()
    elif opt == "Math Mastermind":
        run_math_mastermind()
    else:
        run_snap_and_explain()
# =========================================================
# START APP
# =========================================================
if __name__ == "__main__":
    main()
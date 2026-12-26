# main.py (Streamlit): My AI Toolbox (ACP starter = the Part 1 class app + 4 TODOs)
# It runs as it is. Do the TODOs one by one and run it again after each one.
import io
import streamlit as st
from groq import generate_response
from groq_vision import explain_image, is_safe  # used by Snap & Explain (Part 2)

# TODO 2a: put your name in the math prompt, e.g. "You are a Math Genie built by [Your Name]..."
MATH_SYSTEM = """You are a Math Mastermind built by Hrithvik.
Solve with clear step-by-step reasoning, correct notation, and a final answer.
Verify when possible; mention an alternative method briefly if relevant."""

# TODO 3a: write WORD_SYSTEM, a prompt for a new tool "Word Wizard" that explains a word simply,
#          gives one example sentence and two synonyms.
WORD_SYSTEM = """You are a Word Wizard built by Hrithvik.
Explain the given word in simple language.
Give one clear example sentence using the word.
Give two suitable synonyms."""

CHAT_CSS = """
<style>
.wrap {max-height: 520px; overflow-y: auto; padding-right: 6px;}
.card{border:1px solid #e6e6e6;background:#fff;border-radius:10px;padding:14px 16px;margin:10px 0;
box-shadow:0 1px 2px rgba(0,0,0,0.04);}
.q{font-weight:700;color:#0a6ebd;margin-bottom:8px;}
.meta{display:inline-block;background:#FF9800;color:#fff;padding:2px 8px;border-radius:12px;font-size:12px;margin-left:8px}
.a{white-space:pre-wrap;color:#333;line-height:1.5;}
</style>
"""

def export_txt(history):
    txt = "".join([f"Q{i}: {h['question']}\nA{i}: {h['answer']}\n\n" for i, h in enumerate(history, 1)])
    bio = io.BytesIO(txt.encode("utf-8")); bio.seek(0); return bio

def teaching_answer(q: str) -> str:
    return generate_response(q, temperature=0.3, max_tokens=1024)

def math_answer(q: str, level: str) -> str:
    prompt = f"{MATH_SYSTEM}\n\nDifficulty: {level}\nMath Problem: {q}"
    return generate_response(prompt, temperature=0.1, max_tokens=1024)

# TODO 3b: write word_answer(word) that sends WORD_SYSTEM + the word to generate_response().
def word_answer(word: str) -> str:
    prompt = f"{WORD_SYSTEM}\n\nWord: {word}"
    return generate_response(prompt, temperature=0.3, max_tokens=512)

def run_ai_teaching_assistant():
    st.title("🤖 Hrithvik's AI Teaching Assistant")  # TODO 1b: give this tool your own name and emoji
    st.session_state.setdefault("history_ata", [])
    c1, c2 = st.columns([1, 2])
    if c1.button("🧹 Clear", key="c_ata"): st.session_state.history_ata = []; st.rerun()
    if st.session_state.history_ata:
        c2.download_button("📄 Export", export_txt(st.session_state.history_ata),
                           "AI_Teaching_Assistant_Conversation.txt", "text/plain")
    q = st.text_input("Enter your question:", key="q_ata")
    if st.button("Ask", key="a_ata"):
        if not q.strip(): st.warning("⚠️ Enter a question.")
        else:
            with st.spinner("Thinking..."):
                st.session_state.history_ata.append({"question": q.strip(), "answer": teaching_answer(q.strip())})
            st.rerun()

    if not st.session_state.history_ata: return
    st.markdown(CHAT_CSS, unsafe_allow_html=True)
    html = '<div class="wrap">'
    for i, qa in enumerate(st.session_state.history_ata, 1):
        html += f'<div class="card"><div class="q">Q{i}: {qa["question"]}</div><div class="a">{qa["answer"]}</div></div>'
    st.markdown(html + "</div>", unsafe_allow_html=True)

def run_math_mastermind():
    st.title("🧠 Hrithvik's Math Mastermind")  # TODO 1b: give this tool your own name and emoji
    st.session_state.setdefault("history_mm", [])
    st.session_state.setdefault("k_mm", 0)
    c1, c2 = st.columns([1, 2])
    if c1.button("🧹 Clear", key="c_mm"): st.session_state.history_mm = []; st.rerun()
    if st.session_state.history_mm:
        c2.download_button("📄 Export", export_txt(st.session_state.history_mm),
                           "Math_Mastermind_Solutions.txt", "text/plain")
    with st.form("mm_form", clear_on_submit=True):
        q = st.text_area("Math problem:", height=100, key=f"mm_{st.session_state.k_mm}")
        a, b = st.columns([3, 1])
        go = a.form_submit_button("Solve", width="stretch")
        # TODO 2b: change the levels to ["Beginner", "Regular", "Challenging"]
        lvl = b.selectbox("Level", ["Beginner", "Regular", "Challenging"], index=1)
        if go:
            if not q.strip(): st.warning("⚠️ Enter a problem.")
            else:
                with st.spinner("Solving..."):
                    ans = math_answer(q.strip(), lvl)
                st.session_state.history_mm.insert(0, {"question": q.strip(), "answer": ans, "difficulty": lvl})
                st.session_state.k_mm += 1; st.rerun()

    if not st.session_state.history_mm: return
    st.markdown(CHAT_CSS, unsafe_allow_html=True)
    html = '<div class="wrap">'
    for i, qa in enumerate(st.session_state.history_mm, 1):
        html += (f'<div class="card"><div class="q">Q{i}: {qa["question"]}'
                 f'<span class="meta">{qa["difficulty"]}</span></div>'
                 f'<div class="a">{qa["answer"]}</div></div>')
    st.markdown(html + "</div>", unsafe_allow_html=True)

# TODO 3c: write run_word_wizard(). Copy run_ai_teaching_assistant() and change:
#          the title, the session key ("history_ww"), the widget keys (c_ww, q_ww, a_ww),
#          the export file name, and call word_answer() instead of teaching_answer().
def run_word_wizard():
    st.title("🪄 Hrithvik's Word Wizard")
    st.session_state.setdefault("history_ww", [])
    c1, c2 = st.columns([1, 2])
    if c1.button("🧹 Clear", key="c_ww"): st.session_state.history_ww = []; st.rerun()
    if st.session_state.history_ww:
        c2.download_button("📄 Export", export_txt(st.session_state.history_ww),
                           "Word_Wizard_Conversation.txt", "text/plain")
    q = st.text_input("Enter a word:", key="q_ww")
    if st.button("Explain", key="a_ww"):
        if not q.strip(): st.warning("⚠️ Enter a word.")
        else:
            with st.spinner("Thinking..."):
                st.session_state.history_ww.append({"question": q.strip(), "answer": word_answer(q.strip())})
            st.rerun()

    if not st.session_state.history_ww: return
    st.markdown(CHAT_CSS, unsafe_allow_html=True)
    html = '<div class="wrap">'
    for i, qa in enumerate(st.session_state.history_ww, 1):
        html += f'<div class="card"><div class="q">Q{i}: {qa["question"]}</div><div class="a">{qa["answer"]}</div></div>'
    st.markdown(html + "</div>", unsafe_allow_html=True)


# ✅ placeholder: once you paste Part 2 below, Snap & Explain will work
def run_snap_and_explain():
    st.info("Paste Part 2 code to enable Snap & Explain.")


def main():
    # TODO 1a: add st.set_page_config(page_title=..., page_icon=...) and your own sidebar title
    st.set_page_config(page_title="Hrithvik's AI Toolbox", page_icon="🤖")
    st.sidebar.title("🤖 Hrithvik's AI Toolbox")

    # TODO 4: add "Word Wizard" to the menu below and call run_word_wizard() when it is picked
    st.sidebar.title("Choose AI Feature")
    opt = st.sidebar.selectbox("Feature", ["AI Teaching Assistant", "Math Mastermind", "Word Wizard", "Snap & Explain"],
                               label_visibility="collapsed")
    if opt == "AI Teaching Assistant": run_ai_teaching_assistant()
    elif opt == "Math Mastermind": run_math_mastermind()
    elif opt == "Word Wizard": run_word_wizard()
    else: run_snap_and_explain()

if __name__ == "__main__":
    main()
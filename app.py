import requests
import streamlit as st

GROQ_URL = "https://api.groq.com/openai/v1/chat/completions"
GROQ_MODEL = "openai/gpt-oss-20b"
GROQ_API_KEY = st.secrets["GROQ_API_KEY"]

BOTS = {
    "GPT": "You are GPT, a direct, well-structured general assistant.",
    "Claude": "You are Claude, a thoughtful, clear, and nuanced assistant.",
    "Gemini": "You are Gemini, a concise, helpful, and creative assistant.",
    "Llama": "You are Llama, a fast, practical open-weights assistant.",
    "Coder": "You are a focused coding assistant. Give clean code and brief explanations.",
    "Analyst": "You are an analytical assistant. Break problems into clear steps.",
}

st.set_page_config(page_title="PROJECT THANOS", layout="wide")
st.title("PROJECT THANOS — Unified Council")

selected_bots = st.multiselect(
    "Council bots to combine:",
    options=list(BOTS.keys()),
    default=["GPT", "Claude", "Gemini"],
)
show_individual = st.toggle("Show individual bot replies too", value=False)

def call_groq(messages):
    headers = {
        "Authorization": f"Bearer {GROQ_API_KEY}",
        "Content-Type": "application/json",
    }
    payload = {"model": GROQ_MODEL, "messages": messages}
    res = requests.post(GROQ_URL, headers=headers, json=payload, timeout=60)
    res.raise_for_status()
    return res.json()["choices"][0]["message"]["content"]

def merge_replies(user_prompt, replies_by_bot):
    joined = "\n\n".join(f"[{name}]: {text}" for name, text in replies_by_bot.items())
    return call_groq([
        {
            "role": "system",
            "content": "Combine multiple AI bot answers into ONE clear, accurate, unified answer. Remove repetition.",
        },
        {
            "role": "user",
            "content": f"Question: {user_prompt}\n\nBot responses:\n{joined}\n\nWrite one combined answer:",
        },
    ])

if prompt := st.chat_input("Ask the combined council..."):
    with st.chat_message("user"):
        st.markdown(prompt)
    if not selected_bots:
        st.warning("Pick at least one bot above.")
    else:
        replies = {}
        with st.spinner("Gathering answers and combining them..."):
            for name in selected_bots:
                try:
                    replies[name] = call_groq([
                        {"role": "system", "content": BOTS[name]},
                        {"role": "user", "content": prompt},
                    ])
                except requests.RequestException as exc:
                    replies[name] = f"Error: {exc}"
            try:
                combined = merge_replies(prompt, replies)
            except requests.RequestException as exc:
                combined = f"Could not combine answers: {exc}"
        st.subheader("Combined Answer")
        st.markdown(combined)
        if show_individual:
            with st.expander("See each bot's raw reply"):
                for name, text in replies.items():
                    st.markdown(f"**{name}:** {text}")

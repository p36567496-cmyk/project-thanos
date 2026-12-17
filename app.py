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
        

import streamlit as st
from google import genai
import os

st.set_page_config(page_title="CareerBuddy — AI Career Guidance", page_icon="🎓", layout="centered")

st.title("🎓 CareerBuddy — AI Career Guidance Chatbot")
st.write("Task 4 — EncoderX AI/ML Internship | Ask anything about careers, education, skills, resumes, or interviews.")

# Load API key from Streamlit Secrets or environment variable
api_key = st.secrets.get("GEMINI_API_KEY") or os.getenv("GEMINI_API_KEY")

if not api_key:
    st.error("GEMINI_API_KEY nahi mili. Streamlit App Settings > Secrets mein apni key add karein.")
    st.stop()

client = genai.Client(api_key=api_key)

SYSTEM_PROMPT = (
    "You are CareerBuddy, a professional Career Guidance Counselor. "
    "Rules: "
    "1. Only answer career, education, skills, jobs, resume, and interview questions. "
    "2. For unrelated questions, politely redirect to career topics."
)

# Maintain chat history
if "messages" not in st.session_state:
    st.session_state.messages = []

for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

# Chat input
if prompt := st.chat_input("Apna career sawal yahan likhein..."):
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    with st.chat_message("assistant"):
        try:
            response = client.models.generate_content(
                model="gemini-3.5-flash-lite",
                contents=f"{SYSTEM_PROMPT}\n\nUser: {prompt}"
            )
            reply = response.text
        except Exception as e:
            reply = f"Error aa gaya: {e}"
        st.markdown(reply)
        st.session_state.messages.append({"role": "assistant", "content": reply})

"""My AI Assistant: one app that grows a little in every episode.
Run it with:  streamlit run assistant.py
"""
import os

import streamlit as st
from dotenv import load_dotenv
from google import genai

# ----- Episode 1: connect to the AI -----
load_dotenv()


@st.cache_resource
def connect():
    return genai.Client(api_key=os.environ["GEMINI_API_KEY"])


client = connect()
MODEL = "gemini-3.5-flash-lite"

st.title("My AI Assistant")

# ----- Episode 1: remember the conversation -----
if "chat" not in st.session_state:
    st.session_state.chat = client.chats.create(model=MODEL)
    st.session_state.messages = []

for role, text in st.session_state.messages:
    st.chat_message(role).write(text)

# ----- The chat box -----
if question := st.chat_input("Ask me anything"):
    st.chat_message("user").write(question)
    with st.chat_message("assistant"):
        answer = st.session_state.chat.send_message(question).text
        st.write(answer)
    st.session_state.messages += [("user", question), ("assistant", answer)]

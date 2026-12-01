"""My AI Assistant: one app that grows a little in every episode.
Run it with:  streamlit run assistant.py
"""
import os
from datetime import date

import streamlit as st
from dotenv import load_dotenv
from google import genai
from google.genai import types
from pydantic import BaseModel

# ----- Episode 1: connect to the AI -----
load_dotenv()


@st.cache_resource
def connect():
    return genai.Client(api_key=os.environ["GEMINI_API_KEY"])


client = connect()
MODEL = "gemini-3.5-flash-lite"

st.title("My AI Assistant")

# ----- Episode 2: house rules and a plan form -----
RULES = f"""You are my party-planning assistant. Today is {date.today():%A %d %B %Y}.
Be friendly and short: 5 lines or fewer.
If a plan has no date, ask for the date."""


class Event(BaseModel):
    what: str
    date: str
    time: str
    place: str
    who: str


def make_plan(message):
    reply = client.models.generate_content(
        model=MODEL,
        contents="Turn this message into an event: " + message,
        config=types.GenerateContentConfig(response_mime_type="application/json", response_schema=Event),
    )
    return reply.parsed


CONFIG = types.GenerateContentConfig(system_instruction=RULES)

# ----- Episode 1: remember the conversation -----
if "chat" not in st.session_state:
    st.session_state.chat = client.chats.create(model=MODEL, config=CONFIG)
    st.session_state.messages = []

for role, text in st.session_state.messages:
    st.chat_message(role).write(text)

plan_mode = st.toggle("📋 Make it a plan")

# ----- The chat box -----
if question := st.chat_input("Ask me anything"):
    st.chat_message("user").write(question)
    with st.chat_message("assistant"):
        if plan_mode:
            event = make_plan(question)
            answer = f"**{event.what}**  \n📅 {event.date}  ⏰ {event.time}  \n📍 {event.place}  \n👥 {event.who}"
        else:
            answer = st.session_state.chat.send_message(question).text
        st.write(answer)
    st.session_state.messages += [("user", question), ("assistant", answer)]

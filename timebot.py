import json
import os
from datetime import datetime

import streamlit as st
from dotenv import load_dotenv
from google import genai

from logic import due_items

load_dotenv()
client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))
MODEL = os.getenv("GEMINI_MODEL", "gemini-3.1-flash-lite")

DATA_FILE = "timebot_memory.json"
QUIZ_AFTER_MINUTES = 10


def load():
    try:
        with open(DATA_FILE) as f:
            return json.load(f)
    except (FileNotFoundError, json.JSONDecodeError):
        return {"items": []}


def save(data):
    with open(DATA_FILE, "w") as f:
        json.dump(data, f, indent=4)


st.title("⏰ Timebot")

st.session_state.setdefault("messages", [])
st.session_state.setdefault("pending_quiz", None)

data = load()

for m in st.session_state.messages:
    st.chat_message(m["role"]).markdown(m["content"])

due = due_items(
    data["items"],
    datetime.now(),
    QUIZ_AFTER_MINUTES
)

if due and st.session_state.pending_quiz is None:
    item = due[0]

    response = client.models.generate_content(
        model=MODEL,
        contents=f"Ask one quiz question about: {item['query']}. Do not give the answer."
    )

    st.session_state.pending_quiz = {
        "question": response.text,
        "asked_at": item["asked_at"]
    }

    st.session_state.messages.append({
        "role": "assistant",
        "content": f"Quiz: {response.text}"
    })

    st.rerun()

if user := st.chat_input():
    st.session_state.messages.append({
        "role": "user",
        "content": user
    })

    if st.session_state.pending_quiz:
        quiz = st.session_state.pending_quiz

        response = client.models.generate_content(
            model=MODEL,
            contents=f"""
            Check the student's answer and give brief feedback.
            Question: {quiz["question"]}
            Answer: {user}
            """
        )

        for item in data["items"]:
            if item["asked_at"] == quiz["asked_at"]:
                item["quizzed"] = True
                break

        save(data)
        st.session_state.pending_quiz = None

    else:
        asked_at = datetime.now().isoformat()

        response = client.models.generate_content(
            model=MODEL,
            contents=user
        )

        data["items"].append({
            "query": user,
            "answer": response.text,
            "asked_at": asked_at,
            "quizzed": False
        })

        save(data)

    st.session_state.messages.append({
        "role": "assistant",
        "content": response.text
    })

    st.rerun()
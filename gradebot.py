import os
import random

import streamlit as st
import json
from datetime import datetime
from dotenv import load_dotenv
from google import genai
from google.genai import types

from logic import should_quiz, pick_topic, parse_grade

load_dotenv()
client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))
MODEL = os.getenv("GEMINI_MODEL", "gemini-3.1-flash-lite")
N = 5
def save_grade(query, question, answer, result):
    try:
        with open("grades.json") as f:
            grades = json.load(f)
    except FileNotFoundError:
        grades = []

    grades.append({
        "query": query,
        "question": question,
        "answer": answer,
        "grade": result["grade"],
        "feedback": result["feedback"],
        "time": datetime.now().isoformat()
    })

    with open("grades.json", "w") as f:
        json.dump(grades, f, indent=4)
st.title("📝 Gradebot")

st.session_state.setdefault("messages", [])
st.session_state.setdefault("recent_questions", [])
st.session_state.setdefault("pending_quiz", None)

for m in st.session_state.messages:
    st.chat_message(m["role"]).markdown(m["content"])

if user := st.chat_input():
    st.session_state.messages.append({
        "role": "user",
        "content": user
    })

    if st.session_state.pending_quiz:
        quiz = st.session_state.pending_quiz

        prompt = f"""
        Grade the student's answer.
        Question: {quiz["question"]}
        Answer: {user}

        0 = incorrect
        1 = partially correct
        2 = fully correct

        Return JSON with grade and feedback.
        """

        response = client.models.generate_content(
            model=MODEL,
            contents=prompt,
            config=types.GenerateContentConfig(
                response_mime_type="application/json",
                temperature=0
            )
        )

        result = parse_grade(response.text)
        save_grade(quiz["topic"], quiz["question"], user, result)
        st.session_state.messages.append({
            "role": "assistant",
            "content": f"Grade: {result['grade']}/2\n\n{result['feedback']}"
        })

        st.session_state.pending_quiz = None

    else:
        response = client.models.generate_content(
            model=MODEL,
            contents=user
        )

        st.session_state.messages.append({
            "role": "assistant",
            "content": response.text
        })

        st.session_state.recent_questions.append(user)

        if should_quiz(len(st.session_state.recent_questions), N):
            topic = pick_topic(
                st.session_state.recent_questions,
                random
            )

            response = client.models.generate_content(
                model=MODEL,
                contents=f"Ask one quiz question about: {topic}. Do not give the answer."
            )

            st.session_state.pending_quiz = {
                "topic": topic,
                "question": response.text
            }

            st.session_state.messages.append({
                "role": "assistant",
                "content": f"Quiz: {response.text}"
            })

            st.session_state.recent_questions = []

    st.rerun()
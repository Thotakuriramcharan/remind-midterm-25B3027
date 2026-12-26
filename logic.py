"""Mid-term: pure logic, no Streamlit. The autograder imports THIS file.

Keep every function pure (inputs -> output, no API calls, no files) so it can be
tested. Your three bots import these functions and add the UI + Gemini calls.
"""
import json
from datetime import datetime, timedelta


def should_quiz(question_count: int, n: int = 5) -> bool:
    """True exactly when the counter has reached n (and n, 2n, 3n ... if you never reset)."""
def should_quiz(question_count: int, n: int = 5) -> bool:
    return question_count > 0 and n > 0 and question_count % n == 0

def pick_topic(recent_questions: list, rng) -> str:
    """Return one of recent_questions using rng.choice. Raise ValueError if empty."""
def pick_topic(recent_questions: list, rng) -> str:
    if not recent_questions:
        raise ValueError("No questions available")
    return rng.choice(recent_questions)


def due_items(items: list, now: datetime, minutes: int = 10) -> list:
    """items: [{"query", "asked_at": iso-string, "quizzed": bool}, ...]
    Return the items not yet quizzed whose age is >= `minutes`, oldest first."""
def due_items(items: list, now: datetime, minutes: int = 10) -> list:
    due = []

    for item in items:
        asked_at = datetime.fromisoformat(item["asked_at"])

        if not item["quizzed"] and now - asked_at >= timedelta(minutes=minutes):
            due.append(item)

    return sorted(due, key=lambda item: datetime.fromisoformat(item["asked_at"]))


def parse_grade(raw: str) -> dict:
    """raw: the text Gemini returned for a grading prompt.
    Return {"grade": 0|1|2, "feedback": str}. Must never raise:
    on bad JSON / missing keys / out-of-range grade return {"grade": 1, "feedback": "unparseable"}.
    Hint: models sometimes wrap JSON in ```json fences - strip them."""
def parse_grade(raw: str) -> dict:
    fallback = {"grade": 1, "feedback": "unparseable"}

    if not isinstance(raw, str):
        return fallback

    raw = raw.strip()

    if raw.startswith("```") and raw.endswith("```"):
        raw = raw[3:-3].strip()
        if raw.lower().startswith("json"):
            raw = raw[4:].strip()

    try:
        data = json.loads(raw)
    except (ValueError, RecursionError):
        return fallback

    if not isinstance(data, dict):
        return fallback

    grade = data.get("grade")
    feedback = data.get("feedback")

    if type(grade) is not int or grade not in (0, 1, 2):
        return fallback

    if not isinstance(feedback, str):
        return fallback

    return {"grade": grade, "feedback": feedback}

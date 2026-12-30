# Re-Mind Mid-term — Thotakuri Ram Charan (25B3027)

Winter in Data Science 6.0  
Analytics Club, IIT Bombay

## Overview

This project implements three AI-powered study assistants using
Python, Streamlit and the Gemini API. Each bot automatically
initiates revision quizzes based on previous interactions.

## Project Structure

| File | Purpose |
|------|---------|
| logic.py | Quiz scheduling, topic selection and grade validation |
| counterbot.py | Automatically quizzes after every five questions |
| timebot.py | Quizzes questions that are at least ten minutes old |
| gradebot.py | Evaluates quiz answers and stores graded attempts |
| tests/ | Public tests for core logic |
| requirements.txt | Project dependencies |

## Setup

```bash
git clone https://github.com/Thotakuriramcharan/remind-midterm-25B3027.git
cd remind-midterm-25B3027
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

Create a `.env` file in the project directory.

```env
GEMINI_API_KEY=your_api_key_here
GEMINI_MODEL=gemini-3.1-flash-lite
```

## Running the Bots

### Counterbot

```bash
streamlit run counterbot.py
```

### Timebot

```bash
streamlit run timebot.py
```

### Gradebot

```bash
streamlit run gradebot.py
```

## Testing

```bash
python -m pytest -q
```

## Demo

Screen recording link will be added here.

## How I Built It

- Started with the provided midterm templates.
- Implemented the core decision-making functions in logic.py.
- Used Streamlit session state to maintain conversations.
- Implemented automatic quizzes using question counts and timestamps.
- Used JSON files to store question history and graded attempts.
- Integrated Gemini's structured JSON output for grading.
- Tested the core functions using pytest.

## What I'd Improve

- Improve error handling for temporary API failures.
- Prevent repeated quizzes on similar topics.
- Improve grading consistency using reference answers.

## AI Tools Used

I used ChatGPT to understand Python concepts, assist with
implementation, debug errors and prepare documentation.
I used the Gemini API for generating responses, quiz questions
and evaluating answers. 

## Demo Video

[Watch the Midterm Demonstration](https://drive.google.com/file/d/1sfzk2Fign-iySBczdAFzMhB_-t5E7qQK/view?usp=sharing)

The demonstration covers Counterbot, Timebot, Gradebot,
automatic quiz generation, grading, and JSON persistence.
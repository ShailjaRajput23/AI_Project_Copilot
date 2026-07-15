import requests
import time


def generate_project_plan(title, description, domain, difficulty):

    prompt = f"""
You are an Expert Software Solution Architect.

Generate a complete software project plan for the following project.

Project Title:
{title}

Project Description:
{description}

Domain:
{domain}

Difficulty:
{difficulty}

Rules:

1. Keep the response practical.
2. Do not recommend unnecessary hardware.
3. Prefer Flask as backend unless specified.
4. Prefer HTML, CSS and JavaScript as frontend.
5. Keep the response concise.

Generate the response in EXACTLY the following format.

==================================================
PROJECT OVERVIEW
==================================================

Write a short overview.

==================================================
TECHNOLOGY STACK
==================================================

Frontend:
Backend:
Database:
AI/ML:
Other Tools:

==================================================
SYSTEM ARCHITECTURE
==================================================

Represent the architecture using a simple flow.

Example:

User
↓

Frontend

↓

Flask Backend

↓

AI Module

↓

Database

==================================================
DATABASE SCHEMA
==================================================

Mention only the main database tables.

==================================================
API ENDPOINTS
==================================================

Mention the important REST APIs.

==================================================
DEVELOPMENT ROADMAP
==================================================

Week 1
- Task
- Task
- Task

Week 2
- Task
- Task
- Task

Week 3
- Task
- Task
- Task

Week 4
- Task
- Task
- Task

==================================================
RESUME DESCRIPTION
==================================================

Write 4-5 professional resume points.
"""

    print("Sending request to Ollama...")

    # Start timer
    start = time.time()

    response = requests.post(
    "http://localhost:11434/api/generate",
    json={
        "model": "phi3:latest",
        "prompt": prompt,
        "stream": False,
        "options": {
            "num_predict": 1000,
            "temperature": 0.3,
            "top_p": 0.9
        }
    },
    timeout=120
)

    # End timer
    end = time.time()

    print(f"Generation Time: {end - start:.2f} seconds")
    print("Response received.")

    if response.status_code == 200:
        return response.json()["response"]

    return "Error while generating project plan."
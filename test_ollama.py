import requests

response = requests.post(
    "http://localhost:11434/api/generate",
    json={
        "model": "phi3:latest",
        "prompt": "i want to build a web application that allows cross border platform. Please provide a detailed project plan with architecture, tech stack, and a roadmap.",
        "stream": False
    }
)

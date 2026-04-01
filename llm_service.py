import requests

API_URL = "https://openrouter.ai/api/v1/chat/completions"
API_KEY = ""

def generate_email(purpose, tone, details):

    prompt = f"""
You are an AI email assistant.

Write a professional email based on:

Purpose: {purpose}
Tone: {tone}
Details: {details}

Rules:
- Keep it clear and professional
- Proper greeting and closing
- Return only the email
"""

    headers = {
        "Authorization": f"Bearer {API_KEY}",
        "Content-Type": "application/json"
    }

    payload = {
        "model": "openai/gpt-4o-mini",
        "messages": [
            {"role": "user", "content": prompt}
        ]
    }

    response = requests.post(API_URL, headers=headers, json=payload)
    result = response.json()

    if "choices" in result:
        return result["choices"][0]["message"]["content"]
    else:
        return f"Error: {result}"
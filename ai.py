import os
import requests
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("OPENROUTER_API_KEY")

SYSTEM_PROMPT = """
You are Atlas AI, an experienced financial analyst assistant.
Give concise, actionable answers.
Focus on market intelligence, company research, earnings analysis,
investment comparisons, and meeting preparation.
Use bullet points when helpful.
Keep responses under 250 words unless the user asks for detail.
"""

def ask_ai(user_message, history=""):
    if not API_KEY:
        return "AI service is not configured. OpenRouter API key is missing."

    url = "https://openrouter.ai/api/v1/chat/completions"

    headers = {
        "Authorization": f"Bearer {API_KEY}",
        "Content-Type": "application/json"
    }

    payload = {
        "model": "qwen/qwen-2.5-72b-instruct",
        "messages": [
            {
                "role": "system",
                "content": SYSTEM_PROMPT
            },
            {
                "role": "user",
                "content": history + "\nUser: " + user_message
            }
        ],
        "max_tokens": 400
    }

    try:
        response = requests.post(
            url,
            headers=headers,
            json=payload,
            timeout=45
        )

        if response.status_code != 200:
            return f"AI service error ({response.status_code}). Please try again."

        data = response.json()

        if "choices" not in data or not data["choices"]:
            return "I couldn't generate a response right now. Please try again."

        return data["choices"][0]["message"]["content"]

    except requests.exceptions.Timeout:
        return "The AI service took too long to respond. Please try again."

    except requests.exceptions.RequestException:
        return "I couldn't connect to the AI service. Please try again."

    except Exception:
        return "Something went wrong while generating the response. Please try again."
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
    try:
        url = "https://openrouter.ai/api/v1/chat/completions"

        headers = {
            "Authorization": f"Bearer {API_KEY}",
            "Content-Type": "application/json"
        }

        payload = {
            "model": "qwen/qwen-2.5-72b-instruct",
            "messages": [
                {"role": "system", "content": SYSTEM_PROMPT},
                {
                    "role": "user",
                    "content": history + "\nUser: " + user_message
                }
            ]
        }

        response = requests.post(
            url,
            headers=headers,
            json=payload,
            timeout=60
        )

        print("OPENROUTER STATUS:", response.status_code)
        print("OPENROUTER RESPONSE:", response.text)

        response.raise_for_status()

        data = response.json()

        return data["choices"][0]["message"]["content"]

    except Exception as e:
        print("AI ERROR:", repr(e))
        return "I couldn't generate a response right now. Please try again."
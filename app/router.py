import json
import os
from dotenv import load_dotenv
from groq import Groq
from app.prompts import SYSTEM_PROMPTS, CLASSIFIER_PROMPT

load_dotenv()

client = Groq(api_key=os.getenv("GROQ_API_KEY"))

def classify_intent(message: str) -> dict:
    prompt = CLASSIFIER_PROMPT.format(message=message)

    try:
        response = client.chat.completions.create(
            model="llama-3.3-70b-versatile",
            messages=[{"role": "user", "content": prompt}],
            temperature=0
        )

        content = response.choices[0].message.content.strip()
        result = json.loads(content)

        if "intent" in result and "confidence" in result:
            return result
        else:
            return {"intent": "unclear", "confidence": 0.0}

    except Exception as e:
        print("Classifier error:", e)
        return {"intent": "unclear", "confidence": 0.0}


def route_and_respond(message: str, intent_dict: dict) -> str:

    intent = intent_dict.get("intent", "unclear")
    confidence = intent_dict.get("confidence", 0.0)

    if intent == "unclear" or confidence < 0.7:
        return "I'm not sure what you mean. Are you asking for help with coding, data analysis, writing, or career advice?"

    system_prompt = SYSTEM_PROMPTS.get(intent)

    try:
        response = client.chat.completions.create(
            model="llama-3.3-70b-versatile",
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": message}
            ]
        )

        return response.choices[0].message.content.strip()

    except Exception as e:
        print("Generation error:", e)
        return "Error generating response."
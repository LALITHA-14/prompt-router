# app/main.py

import os
from dotenv import load_dotenv

# Load environment variables FIRST
load_dotenv()

from app.router import classify_intent, route_and_respond
from app.utils import log_route

def main():
    print("=== AI Prompt Router CLI ===")

    while True:
        user_message = input("\nYou: ")

        if user_message.lower() in ["exit", "quit"]:
            break

        intent = classify_intent(user_message)
        response = route_and_respond(user_message, intent)

        log_route(user_message, intent, response)

        print(f"Intent: {intent['intent']} (Confidence: {intent['confidence']})")
        print(f"AI: {response}")

if __name__ == "__main__":
    main()
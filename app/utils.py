# app/utils.py
import json

def log_route(user_message: str, intent_dict: dict, final_response: str, file_path="route_log.jsonl"):
    log_entry = {
        "user_message": user_message,
        "intent": intent_dict.get("intent"),
        "confidence": intent_dict.get("confidence"),
        "final_response": final_response
    }
    with open(file_path, "a") as f:
        f.write(json.dumps(log_entry) + "\n")
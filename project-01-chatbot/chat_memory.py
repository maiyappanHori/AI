import json
import os

from config import SYSTEM_PROMPT, MEMORY_FILE


def get_system_message():
    return {
        "role": "system",
        "content": SYSTEM_PROMPT
    }


def create_memory():
    return [get_system_message()]


def load_memory():
    if not os.path.exists(MEMORY_FILE):
        return create_memory()

    try:
        with open(MEMORY_FILE, "r", encoding="utf-8") as file:
            messages = json.load(file)

        if not messages:
            return create_memory()

        # Ensure first message is always the latest system prompt
        if messages[0].get("role") != "system":
            messages.insert(0, get_system_message())
        else:
            messages[0] = get_system_message()

        return messages

    except (json.JSONDecodeError, OSError):
        return create_memory()


def save_memory(messages):
    with open(MEMORY_FILE, "w", encoding="utf-8") as file:
        json.dump(messages, file, indent=4, ensure_ascii=False)


def clear_memory():
    messages = create_memory()
    save_memory(messages)
    return messages


def add_user_message(messages, user_input):
    messages.append({
        "role": "user",
        "content": user_input
    })


def add_assistant_message(messages, assistant_response):
    messages.append({
        "role": "assistant",
        "content": assistant_response
    })
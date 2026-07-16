from chat_memory import (
    load_memory,
    save_memory,
    clear_memory,
    add_user_message,
    add_assistant_message
)
from ollama_client import stream_ai_response


def main():
    print("AI Chatbot started.")
    print("Type 'exit' to stop.")
    print("Type 'history' to get the history message.")
    print("Type 'clear' to clear memory.\n")

    messages = load_memory()

    while True:
        user_input = input("You: ")

        if user_input.lower() == "exit":
            save_memory(messages)
            print("AI: Memory saved. Goodbye!")
            break

        if user_input.lower() == "clear":
            messages = clear_memory()
            print("AI: Memory cleared.\n")
            continue

        if user_input.lower() == "history":
            print(f"AI: Current memory has {len(messages)} messages.\n")
            continue

        add_user_message(messages, user_input)

        ai_response = stream_ai_response(messages)

        add_assistant_message(messages, ai_response)

        save_memory(messages)


main()
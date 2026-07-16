import json
import urllib.request
import urllib.error

from config import MODEL_NAME, OLLAMA_URL, OPTIONS


def stream_ai_response(messages):
    request_data = {
        "model": MODEL_NAME,
        "messages": messages,
        "stream": True,
        "options": OPTIONS
    }

    json_data = json.dumps(request_data).encode("utf-8")

    request = urllib.request.Request(
        OLLAMA_URL,
        data=json_data,
        headers={"Content-Type": "application/json"},
        method="POST"
    )

    full_response = ""

    try:
        with urllib.request.urlopen(request) as response:
            print("\nAI: ", end="", flush=True)

            for line in response:
                if not line:
                    continue

                json_line = line.decode("utf-8").strip()

                if not json_line:
                    continue

                response_data = json.loads(json_line)

                if "message" in response_data:
                    chunk = response_data["message"].get("content", "")
                    print(chunk, end="", flush=True)
                    full_response += chunk

                if response_data.get("done") is True:
                    break

            print("\n")

        return full_response

    except urllib.error.URLError as error:
        error_message = f"Unable to connect to Ollama: {error}"
        print("\nAI:", error_message)
        return error_message

    except json.JSONDecodeError as error:
        error_message = f"Invalid JSON received from Ollama: {error}"
        print("\nAI:", error_message)
        return error_message
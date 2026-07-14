import requests


OLLAMA_URL = "http://localhost:11434/api/chat"

MODEL = "llama3"


def chat_with_ai(messages):

    data = {
        "model": MODEL,
        "messages": messages,
        "stream": False
    }


    response = requests.post(
        OLLAMA_URL,
        json=data
    )


    result = response.json()


    return result["message"]["content"]
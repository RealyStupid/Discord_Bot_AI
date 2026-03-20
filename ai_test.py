import requests
import json

def ask_ai(prompt:str) -> str:
    response = requests.post(
        "http://localhost:11434/api/generate",
        json={
            "model":"llama3",
            "prompt": prompt
        },
        stream=True
    )

    full_response = ""
    for line in response.iter_lines():
        if line:
            data = json.loads(line.decode("utf-8"))
            full_response += data.get("response", "")

    return full_response

if __name__ == "__main__":
    user_input = input("Prompt: ")
    answer = ask_ai(user_input)
    print("\nAI says:\n", answer)
import requests

url = "http://localhost:11434/api/chat"
messages = []

def send_message(messages):
    payload = {
            "model" : "qwen3:4b",
            "messages" : messages,
            "stream" : False
        }
    try:
        response = requests.post(url, json=payload, timeout=500)
        response.raise_for_status()

        ai_response = response.json()

        return ai_response
    except requests.exceptions.RequestException as e:
        print(f"Unexpected error: {e}")
        return None

def display_response(ai_response):
    print("Response received successfully")
    print(ai_response["message"]["content"])

def main():
    messages = []

    while True:
        prompt = input("Ask your AI agent anything! ('exit' to stop!):  ").strip()
        if not prompt:
            print("Please enter something!")
            continue
        if prompt.lower() == "exit":
            break
        messages.append({
            "role" : "user",
            "content" : prompt
        })
        ai_response = send_message(messages)


        if ai_response is None:
            print("Message failed to send!")
            messages.pop()
        else:
            messages.append(ai_response["message"])
            display_response(ai_response)



if __name__ == "__main__":
    main()
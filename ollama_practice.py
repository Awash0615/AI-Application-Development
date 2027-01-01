import requests
import json

url = "http://localhost:11434/api/chat"
messages = []

def send_message(messages):
    payload = {
            "model" : "qwen3:4b",
            "messages" : messages,
            "stream" : False,
            "format" : "json"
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
    
    try:
        json_response = json.loads(ai_response["message"]["content"])
        if isinstance(json_response, dict):
            print(f"Issue Category: {json_response.get('category', 'Not Provided')}\nIssue Priority: {json_response.get('priority', 'Not Provided')}\nIssue Description: {json_response.get('issue', 'Not Provided')}")
        else:
            print("Response is not a dictionary!")
    except json.JSONDecodeError as e:
        print(f"Invalid JSON response : {e}")
    

def main():
    messages = [
        {
            "role": "system",
            "content": """You are a helpful IT support assistant.
                        Explain technical problems in simple language.

                        Return every troubleshooting response as a JSON object
                        containing exactly these lowercase keys:
                        - category
                        - priority
                        - issue

                        Use descriptive string values for each field."""
        }
    ]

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
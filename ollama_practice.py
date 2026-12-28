import requests

url = "http://localhost:11434/api/generate"
while True:
    prompt = input("Ask your AI agent anything! ('exit' to stop!):  ").strip()
    if not prompt:
        print("Please enter something!")
        continue
    if prompt.lower() == "exit":
        break
    payload = {
    "model" : "qwen3:4b",
    "prompt" : prompt,
    "stream" : False
    }


    try:

        response = requests.post(url, json=payload, timeout=500)
        response.raise_for_status()

        ai_response = response.json()

        print("Response received successfully!")
        print(response.status_code)
        print(ai_response['response'])

    except requests.exceptions.RequestException as e:
        print(f"Unexpected error: {e}")

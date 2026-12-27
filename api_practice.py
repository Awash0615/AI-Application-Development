import requests

url = "https://jsonplaceholder.typicode.com/posts/1"

try:
    response = requests.get(url, timeout=5)
    response.raise_for_status()

    post = response.json()

    print(post["title"])
    print(post["body"])
except requests.exceptions.RequestException as e:
    print(f"Unexpected error: {e}")


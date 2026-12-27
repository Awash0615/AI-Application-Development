import requests

url = "https://jsonplaceholder.typicode.com/posts"

new_post = {
    "title": "My first API project",
    "body": "Learning Python API integration",
    "userId": 1
}

try:
    response = requests.post(url, json=new_post, timeout=5)
    response.raise_for_status()

    created_post = response.json()

    print("Post created successfully!")
    print(created_post)
    print(response.status_code)

except requests.exceptions.RequestException as e:
    print(f"API request failed: {e}")
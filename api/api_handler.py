import requests

API_URL = "https://jsonplaceholder.typicode.com/posts"

def send_event(event):
    try:
        response = requests.post(API_URL, json=event, timeout=5)
        print("API Response:", response.status_code)
    except requests.exceptions.RequestException as e:
        print("API Error:", e)

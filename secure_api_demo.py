
import os
import requests

api_key = os.getenv("DEMO_API_KEY")
if not api_key:
    raise RuntimeError("Set DEMO_API_KEY before running the app")

headers = {"Authorization": f"Bearer {api_key}"}
response = requests.get(
    "https://api.example.com/v1/items",
    headers=headers,
    timeout=10
)
response.raise_for_status()
print("Request completed:", response.status_code)

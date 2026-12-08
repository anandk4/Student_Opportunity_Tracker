
import requests

url = "https://jsonplaceholder.typicode.com/todos/1"

try:
    response = requests.get(url, timeout=10)
    response.raise_for_status()

    todo = response.json()
    print("Title:", todo["title"])
    print("Completed:", todo["completed"])

except requests.exceptions.Timeout:
    print("The service took too long to respond.")
except requests.exceptions.HTTPError as error:
    print("API returned an HTTP error:", error)
except requests.exceptions.RequestException as error:
    print("Could not complete the request:", error)

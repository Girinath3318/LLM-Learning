
import requests

url = "https://jsonplaceholder.typicode.com/posts"

headers = {
    "Accept": "application/json",
    "User-Agent": "MyPythonApplication"
}

response = requests.get(url, headers=headers)

print("Status Code:", response.status_code)

print("Response Headers:")
print(response.headers)

print("Content Type:")
print(response.headers.get("Content-Type"))

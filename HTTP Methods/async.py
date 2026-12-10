# Example 1: Basic API exception handling

import requests

url = "https://jsonplaceholder.typicode.com/posts"

try:
    response = requests.get(url,timeout=5)
    data = response.json()

    print("Status Code:", response.status_code)
    print(data[0])

except requests.exceptions.RequestException as e:
    print("Something went wrong:", e)


    
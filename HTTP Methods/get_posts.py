
import requests

# # url = "https://jsonplaceholder.typicode.com/posts"
url = "https://jsonplaceholder.typicode.com/users"

response = requests.get(url)

print("Status Code:", response.status_code)

data = response.json()

# print(data)
# print(data[0])
print(data[0]["address"])


## To handle the GET request Failures



url = "https://jsonplaceholder.typicode.com/posts/999999" #this is wrong url to check the status


response = requests.get(url)

if response.status_code == 200:
    print("Request successful")
    print(response.json())

elif response.status_code == 404:
    print("Resource not found",response.status_code)

elif response.status_code == 401:
    print("Authentication required")

elif response.status_code == 403:
    print("Access forbidden")

elif response.status_code >= 500:
    print("Server error")

else:
    print("Request failed:", response.status_code)
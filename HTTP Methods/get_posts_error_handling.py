
import requests

url = "https://jsonplaceholder.typicode.com/posts"

try:
    # Send GET request
    response = requests.get(url, timeout=(3, 10))

    # Check for HTTP errors
    response.raise_for_status()

    # Convert JSON into Python data
    data = response.json()

    # Display the response
    print("Status Code:", response.status_code)
    print("Total Posts:", len(data))
    print("First Post:", data[0]["title"])

except requests.exceptions.Timeout:
    print("Request timed out. Please try again.")

except requests.exceptions.ConnectionError:
    print("Connection failed. Check your internet or URL.")

except requests.exceptions.HTTPError as e:
    print("HTTP error:", e)

except requests.exceptions.JSONDecodeError:
    print("Invalid JSON response.")

except requests.exceptions.RequestException as e:
    print("Unexpected request error:", e)

except (KeyError, IndexError) as e:
    print("Unexpected response structure:", e)

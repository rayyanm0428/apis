import requests
import os

api_key="ABC123"
url = "https://example.com/users"
headers={
    "Authorization": f"Bearer {api_key}",
    "Accept": "application/json"
}

try:
    response=requests.get(url=url, headers=headers)

    response.raise_for_status()

    print(response.json())
except requests.exceptions.HTTPError:
    print("HTTP error", response.status_code)
except requests.exceptions.ConnectionError:
    print("Could not connect to the server")
except requests.exceptions.Timeout:
    print("the request timed out")
except requests.exceptions.RequestException:
    print("Something went wrong")
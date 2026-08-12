import requests

response = requests.get("https://dummyjson.com/users")


print(response)
print(response.status_code)
data = response.json()
print(data["users"][0]["firstName"])
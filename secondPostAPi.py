import requests

data={}

titl = input("Enter the title: ")
bod = input("Enter the body: ")
userI = int(input("Enter the UserID: "))

data["title"] = titl
data["body"] = bod
data["UserId"] = userI

response = requests.post("https://jsonplaceholder.typicode.com/posts",json=data)

print(response.status_code)
print(response.json())
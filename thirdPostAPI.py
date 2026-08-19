import requests

data={}

nam = input("Enter name: ")
emai = input("Enter email: ")
bod = input("Enter body: ")
postI = int(input("Enter postID: "))

data["name"]=nam
data["email"]=emai
data["body"]=bod
data["postID"]=postI

response = requests.post("https://jsonplaceholder.typicode.com/comments",json=data)

print(response.status_code)
print(response.json())

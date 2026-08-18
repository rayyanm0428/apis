import requests

response = requests.get("https://dummyjson.com/todos")

data = response.json()

print("Things to Do:")
for i in range(len(data["todos"])):
    if data["todos"][i]["completed"] == False:
        print(data["todos"][i]["todo"])

print("")
print("Tasks I have completed:")
for i in range(len(data["todos"])):
    if data["todos"][i]["completed"] == True:
        print(data["todos"][i]["todo"])

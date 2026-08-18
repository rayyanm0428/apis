import requests

response = requests.get("https://dummyjson.com/carts")

data = response.json()

#print(data)

totals = []

for i in range(len(data["carts"])):
    totals.append(data["carts"][i]["total"])

totals.sort(reverse=True)

for i in totals:
    for j in range(len(data["carts"])):
        if data["carts"][j]["total"] == i:
            print("ID:", data["carts"][j]["id"],"Total:", i)
import requests

response = requests.get("https://dummyjson.com/products")

print(response)
#print(response.json())
data = response.json()

#print(data["products"][0])

max = len(data["products"])
for i in range(max):
    total = 0
    print("Title:",data["products"][i]["title"])
    print("Description:",data["products"][i]["description"])
    print("Category:",data["products"][i]["category"])
    print("Price:",data["products"][i]["price"])
    print("Tags:",data["products"][i]["tags"])

    for j in range(len(data["products"][i]["reviews"])):
        total += data["products"][i]["reviews"][j]["rating"]

    print("Average rating of this product is:",total/len(data["products"][i]["reviews"]))

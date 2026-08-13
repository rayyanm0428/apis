import requests

response = requests.get("https://dummyjson.com/users")


print(response)
print(response.status_code)
data = response.json()
print(len(data["users"]))
#print(data["users"][0])
for i in range(len(data["users"])):
    print("Full Name:",data["users"][i]["firstName"],data["users"][i]["maidenName"],data["users"][i]["lastName"])
    print("Age:",data["users"][i]["age"])
    print("Gender:",data["users"][i]["gender"])
    print("Email:",data["users"][i]["email"])
    print("Phone:",data["users"][i]["phone"])
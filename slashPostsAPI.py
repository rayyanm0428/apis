import requests

response = requests.get("https://dummyjson.com/posts")

data = response.json()

#print(data)

max = len(data["posts"])

likes = []

print("These are the top liked posts: ")
for i in range(max):
    likes.append(data["posts"][i]["reactions"]["likes"])

likes.sort(reverse=True)

for j in likes:
    for i in range(max):
        if data["posts"][i]["reactions"]["likes"] == j:
            print(data["posts"][i]["title"])

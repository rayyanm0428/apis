import requests

data={
    "id": 1,
    "title": "Updated Post",
    "body": "I completely replaced the old post",
    "userId": 1
    
}

response = requests.put("https://jsonplaceholder.typicode.com/posts/1",json=data)

print(response.status_code)
print(response.json())
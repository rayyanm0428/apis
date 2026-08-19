import requests

data={
    "title": "new product",
    "price": 500
}

product2={
    "title": "2nd product",
    "price": 800
}

response = requests.post("https://dummyjson.com/products/add",json=product2)

print(response.status_code)
print(response.json())
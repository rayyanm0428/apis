import requests

def get_cart():

    response = requests.get("https://dummyjson.com/carts")
    data = response.json()

    totals = []

    for i in range(len(data["carts"])):
        totals.append(data["carts"][i]["total"])

    totals.sort(reverse=True)

    for i in totals:
        for j in range(len(data["carts"])):
            if data["carts"][j]["total"] == i:
                print("ID:", data["carts"][j]["id"],"Total:", i)

def get_post():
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

def add_product():

    data={}

    titl = input("Enter name of product: ")
    pric = int(input("Enter price of product: "))

    data["title"] = titl
    data["price"] = pric

    response = requests.post("https://dummyjson.com/products/add",json=data)

    print(response.status_code)
    print(response.json())

def add_post():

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

def menu():
    while True:
        print("1. Get Cart")
        print("2. Get Post")
        print("3. Add Product")
        print("4. Add Post")
        print("5. Exit")

        choice = input("Enter choice: ")

        if choice == "1":
            get_cart()
        elif choice == "2":
            get_post()
        elif choice == "3":
            add_product()
        elif choice == "4":
            add_post()
        elif choice == "5":
            print("Ending Program")
            break
        else:
            print("1-5 are the only valid options")
menu()
import requests

def all_tasks():

    values={}

    comp = int(input("Enter the userID of the task: "))

    response = requests.get("https://jsonplaceholder.typicode.com/todos",json=values)

    work = response.status_code // 100

    if work != 2:
        print("API isn't working")
        return

    data = response.json()

    for i in range(len(data)):
        if data[i]["userId"] == comp:
            print(data[i])


def one_task():
    response = requests.get("https://jsonplaceholder.typicode.com/todos/1")

    work = response.status_code // 100

    if work != 2:
        print("API isn't working")
        return


    print(response.json())

def create_task():

    data={}

    data["userId"] = int(input("Enter userId: "))
    data["id"] = int(input("Enter id: "))
    data["title"] = input("Enter title: ")
    data["completed"] = bool(input("Enter if completed: "))

    response = requests.post("https://jsonplaceholder.typicode.com/todos",json=data)
    work = response.status_code // 100
    
    if work != 2:
        print("API isn't working")
        return

    print(response.json())


def replace_task():

    data={}

    data["userId"] = int(input("Enter userId: "))
    data["id"] = int(input("Enter id: "))
    data["title"] = input("Enter title: ")
    data["completed"] = bool(input("Enter if completed: "))

    response = requests.put("https://jsonplaceholder.typicode.com/todos/1",json=data)

    work = response.status_code // 100
    
    if work != 2:
        print("API isn't working")
        return

    print(response.json())

def delete_task():
    response = requests.delete("https://jsonplaceholder.typicode.com/todos/1")
    work = response.status_code // 100

    if work != 2:
        print("API isn't working")
        return
    
    print(response.json())

def menu():
    while True:
        print("1. View all tasks")
        print("2. View one task")
        print("3. Create task")
        print("4. Replace task")
        print("5. Delete task")
        print("6. Exit")

        choice = input("Enter choice: ")

        if choice == "1":
            all_tasks()
        elif choice == "2":
            one_task()
        elif choice == "3":
            create_task()
        elif choice == "4":
            replace_task()
        elif choice == "5":
            delete_task()
        elif choice == "6":
            print("Ending Program")
            break
        else:
            print("1-6 are the only valid options")
menu()
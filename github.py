import os
from dotenv import load_dotenv
import requests

load_dotenv()

def git_authentication():

    token=os.getenv("GITHUB_TOKEN")

    headers={
        "Authorization": f"Bearer {token}",
        "Accept": "application/vnd.github+json"
    }

    try:

        response=requests.get(
            "https://api.github.com/user",
            headers=headers
        )

        response.raise_for_status
        print(response.json())
    except requests.exceptions.HTTPError:
        print("HTTP Error", response.status_code)
    except requests.exceptions.Timeout:
        print("Request timed out")
    except requests.exceptions.ConnectionError:
        print("Could not connect with github")
    except requests.exceptions.RequestException as e:
        print("Request failed:", e)

def search_user(name):

    token=os.getenv("GITHUB_TOKEN")
    
    headers={
        "Authorization": f"Bearer {token}",
        "Accept": "application/vnd.github+json"
    }
    
    try:
    
        response=requests.get(
            f"https://api.github.com/users/{name}",
            headers=headers
        )
    
        response.raise_for_status
        print(response.json())
    except requests.exceptions.HTTPError:
        print("HTTP Error", response.status_code)
    except requests.exceptions.Timeout:
        print("Request timed out")
    except requests.exceptions.ConnectionError:
        print("Could not connect with github")
    except requests.exceptions.RequestException as e:
        print("Request failed:", e)

def get_repo(username):
    token=os.getenv("GITHUB_TOKEN")
        
    headers={
        "Authorization": f"Bearer {token}",
        "Accept": "application/vnd.github+json"
    }
        
    try:
        
        response=requests.get(
            f"https://api.github.com/users/{username}/repos",
            headers=headers
        )
        data = response.json()
        response.raise_for_status
        print("The following repositories for this user are public")
        for i in range(len(data)):
            print(data[i]["full_name"])
            print(data[i]["owner"]["login"])
        #print(data["repos_url"])
    except requests.exceptions.HTTPError:
        print("HTTP Error", response.status_code)
    except requests.exceptions.Timeout:
        print("Request timed out")
    except requests.exceptions.ConnectionError:
        print("Could not connect with github")
    except requests.exceptions.RequestException as e:
        print("Request failed:", e)

def search_repo(term):
    token=os.getenv("GITHUB_TOKEN")
    
    headers={
        "Authorization": f"Bearer {token}",
        "Accept": "application/vnd.github+json"
    }

    params={
        "q": term

    }
    
    try:
    
        response=requests.get(
            f"https://api.github.com/search/repositories",
            headers=headers,
            params=params
        )
        data = response.json()
        response.raise_for_status
        #print(response.json())
        for i in range(10):
            print("Repo Name:",data["items"][i]["name"])
            print("Repo Owner:",data["items"][i]["owner"]["login"])
            print()
        #for i in range(data["total_count"]):
        #    print(data["items"][i]["name"])

    except requests.exceptions.HTTPError:
        print("HTTP Error", response.status_code)
    except requests.exceptions.Timeout:
        print("Request timed out")
    except requests.exceptions.ConnectionError:
        print("Could not connect with github")
    except requests.exceptions.RequestException as e:
        print("Request failed:", e)

def menu():
    while True:

        print("Hello, pick an option")
        print("1. Git Authentication")
        print("2. Search User")
        print("3. Get Repositories")
        print("4. Search Repository")
        print("5. Exit")
        
        choice = input("Enter choice: ")

        if choice == "1":
            git_authentication()
        elif choice == "2":
            name = input("Type in the username of the user you'd like to search: ")
            search_user(name)
        elif choice == "3":
            name = input("Type in the username of who's repositories you want to look at: ")
            get_repo(name)
        elif choice == "4":
            name = input("Type in the repository you are looking for: ")
            search_repo(name)
        elif choice == "5":
            break
        else:
            print("Invalid, Please select a number 1-5")
menu()
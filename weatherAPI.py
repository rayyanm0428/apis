import requests
import os
from dotenv import load_dotenv

load_dotenv()

api_key = os.getenv("WEATHER_API_KEY")

def info(place):

    url="https://api.openweathermap.org/data/2.5/weather"

    params = {
        "q": place,
        "appid": api_key,
        "units": "metric"
    }



    try:

        response=requests.get(url=url,params=params,timeout=5)

        response.raise_for_status()

        data=response.json()

        feels = data["main"]["feels_like"]
        press = data["main"]["pressure"]
        speed = data["wind"]["speed"]


        print("Feels like:",feels)
        print("Pressure:",press)
        print("Wind speed:",speed)


    except requests.exceptions.HTTPError:
        print("HTTP error:", response.status_code)
    except requests.exceptions.Timeout:
        print("Request timed out.")
    except requests.exceptions.RequestException as e:
        print("Request failed:", e)


def menu():

    while True:

        print("1. Check for City")
        print("2. Exit")

        choice = input("Please enter your choice: ")

        if choice == "1":
            city = input("Enter cities: ")
            cities=city.split()
            for i in cities:
                print("Info for:", i)
                info(i)
                print()
        elif choice == "2":
            break

menu()
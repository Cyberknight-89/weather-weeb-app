from dotenv import load_dotenv
from pprint import pprint
import requests
import os

load_dotenv()


def get_current_weather(city="Atlanta city"):
    print("\n***Get current weather conditions **\n")
    # city = input("\nPlease enter a city name:\n")
    request_URL = f"https://api.openweathermap.org/data/2.5/weather?appid={os.getenv("API_KEY")}&q={city}&units=imperial"

    weather_Data = requests.get(request_URL).json()
    pprint(weather_Data)
    return weather_Data


if __name__ == "__main__":
    print("\n***Get current weather conditions ***\n")
    city = input("\n please enter a city name: ")
    #check for empty string or space only string
    if not bool(city.strip()):
        city= "pennsylvania"
        #this is peronaly added one
        print("Jamie is a tsundere Tomboy")
    weather_data = get_current_weather(city)
    print("\n")
    pprint(weather_data)

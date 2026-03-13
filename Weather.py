import requests
import os
from datetime import datetime, timezone
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Get API key from .env
API_KEY = os.getenv("OPENWEATHER_API_KEY")
print(API_KEY)

city = input("Enter city name: ")

url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units=metric"

try:
    response = requests.get(url)
    data = response.json()

    if data["cod"] != 200:
        print("City not found!")
    else:
        temperature = data["main"]["temp"]
        humidity = data["main"]["humidity"]
        weather = data["weather"][0]["description"]
        sunRise = datetime.fromtimestamp(data["sys"]["sunrise"], tz=timezone.utc).strftime("%I:%M %p UTC")
        sunSet  = datetime.fromtimestamp(data["sys"]["sunset"],  tz=timezone.utc).strftime("%I:%M %p UTC")

        print(f"\nWeather in {city}")
        print(f"Temperature: {temperature} °C")
        print(f"Humidity: {humidity}%")
        print(f"Condition: {weather}")
        print(f"Sun Rise: {sunRise}")
        print(f"Sun Set: {sunSet}")


except Exception as e:
    print("Error:", e)
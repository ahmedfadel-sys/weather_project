import os

import requests
from dotenv import load_dotenv

# 1) Load the secret API key from the .env file
load_dotenv()
API_KEY = os.getenv("API_KEY")

URL = "https://api.openweathermap.org/data/2.5/weather"


# 2) A class to store and organize the data we get from the API
class Weather:
    def __init__(self, city, country, temperature, feels_like,
                 humidity, wind_speed, description):
        self.city = city
        self.country = country
        self.temperature = temperature
        self.feels_like = feels_like
        self.humidity = humidity
        self.wind_speed = wind_speed
        self.description = description

    def summary(self):
        """Return a nicely formatted text summary."""
        line = "=" * 35
        return (
            f"{line}\n"
            f" Weather in {self.city}, {self.country}\n"
            f"{line}\n"
            f" Condition   : {self.description.title()}\n"
            f" Temperature : {self.temperature} °C\n"
            f" Feels like  : {self.feels_like} °C\n"
            f" Humidity    : {self.humidity} %\n"
            f" Wind speed  : {self.wind_speed} m/s\n"
            f"{line}"
        )


# 3) Call the API, parse the JSON, and build a Weather object
def get_weather(city):
    params = {"q": city, "appid": API_KEY, "units": "metric"}
    response = requests.get(URL, params=params, timeout=10)
    response.raise_for_status()   # raises an error if the request failed
    data = response.json()        # JSON text -> Python dictionary

    return Weather(
        city=data["name"],
        country=data["sys"]["country"],
        temperature=data["main"]["temp"],
        feels_like=data["main"]["feels_like"],
        humidity=data["main"]["humidity"],
        wind_speed=data["wind"]["speed"],
        description=data["weather"][0]["description"],
    )


def main():
    if not API_KEY:
        print("Error: API_KEY not found. Check your .env file.")
        return

    city = input("Enter a city name: ").strip()

    try:
        weather = get_weather(city)
        print(weather.summary())
    except requests.exceptions.HTTPError as error:
        if error.response.status_code == 404:
            print(f"City '{city}' was not found.")
        elif error.response.status_code == 401:
            print("Invalid API key. Check your .env file.")
        else:
            print(f"HTTP error: {error}")
    except requests.exceptions.RequestException as error:
        print(f"Connection problem: {error}")


if __name__ == "__main__":
    main()

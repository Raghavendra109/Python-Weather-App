
import requests
from datetime import datetime

def get_city_coordinates(city):
    url = "https://geocoding-api.open-meteo.com/v1/search"

    params = {
        "name": city,
        "count": 1,
        "language": "en",
        "format": "json"
    }

    response = requests.get(url, params=params)
    data = response.json()

    results = data.get("results", [])

    if not results:
        return None

    place = results[0]

    return {
        "name": place["name"],
        "country": place.get("country", "Unknown"),
        "latitude": place["latitude"],
        "longitude": place["longitude"],
        "timezone": place.get("timezone", "auto")
    }

def get_weather(city):

    location = get_city_coordinates(city)

    if not location:
        print("City not found!")
        return

    url = "https://api.open-meteo.com/v1/forecast"

    params = {
        "latitude": location["latitude"],
        "longitude": location["longitude"],
        "current": [
            "temperature_2m",
            "relative_humidity_2m",
            "apparent_temperature",
            "is_day",
            "precipitation",
            "rain",
            "showers",
            "snowfall",
            "weather_code",
            "wind_speed_10m"
        ],
        "daily": [
            "temperature_2m_max",
            "temperature_2m_min"
        ],
        "timezone": "auto"
    }

    response = requests.get(url, params=params)
    data = response.json()

    current = data["current"]
    daily = data["daily"]

    print("\n========== WEATHER REPORT ==========")
    print("City:", location["name"])
    print("Country:", location["country"])
    print("Local Time:", current["time"])

    print("Temperature:", current["temperature_2m"], "°C")
    print("Feels Like:", current["apparent_temperature"], "°C")
    print("Humidity:", current["relative_humidity_2m"], "%")
    print("Wind Speed:", current["wind_speed_10m"], "km/h")
    print("Precipitation:", current["precipitation"], "mm")
    print("Rain:", current["rain"], "mm")
    print("Showers:", current["showers"], "mm")
    print("Snowfall:", current["snowfall"], "cm")

    print("Today's High:", daily["temperature_2m_max"][0], "°C")
    print("Today's Low:", daily["temperature_2m_min"][0], "°C")

    print("====================================")

city = input("Enter city name: ")
get_weather(city)
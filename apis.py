import requests

API_KEY = "33c1e8cdd3dbffd8b86f86e22a058518"
BASE_URL = "https://api.openweathermap.org/data/2.5/weather"


def get_weather(city, units="metric"):
    """
    Fetch and print current weather data for a given city.

    units:
        metric   -> Celsius, m/s
        imperial -> Fahrenheit, mph
        standard -> Kelvin
    """
    params = {
        "q": city,
        "appid": API_KEY,
        "units": units
    }

    response = requests.get(BASE_URL, params=params)

    if response.status_code != 200:
        print("Error fetching weather data:", response.json().get("message"))
        return

    data = response.json()

    temperature = data["main"]["temp"]
    humidity = data["main"]["humidity"]
    wind_speed = data["wind"]["speed"]

    print(f"\nWeather in {city}:")
    print(f"Temperature: {temperature}°")
    print(f"Humidity: {humidity}%")
    print(f"Wind Speed: {wind_speed} m/s")


if __name__ == "__main__":
    city_name = input("Enter city name: ")
    unit_choice = input("Units (metric/imperial/standard) [metric]: ") or "metric"

    get_weather(city_name, unit_choice)
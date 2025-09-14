import requests

# Replace with your OpenWeatherMap API key
API_KEY = "8ef3030c6d4d8fb61740eabc54336a10"

BASE_URL = "https://api.openweathermap.org/data/2.5/weather"

def get_weather(city):
    params = {"q": city, "appid": API_KEY, "units": "metric"}
    response = requests.get(BASE_URL, params=params)

    if response.status_code == 200:
        data = response.json()
        city_name = data["name"]
        temp = data["main"]["temp"]
        humidity = data["main"]["humidity"]
        weather = data["weather"][0]["description"]

        print(f"\nWeather in {city_name}:")
        print(f"🌡 Temperature: {temp}°C")
        print(f"💧 Humidity: {humidity}%")
        print(f"⛅ Condition: {weather}")
    else:
        print("❌ Error: Unable to fetch weather data. Please check the city name or API key.")

if __name__ == "__main__":
    city = input("Enter city name: ")
    get_weather(city)

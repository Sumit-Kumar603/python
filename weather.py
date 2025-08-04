import requests

def get_weather(city_name):
    API_KEY = "40e243dc510c4fb19c3133358252407"  # ← Yahan apna OpenWeatherMap API key daalein
    BASE_URL = "https://api.openweathermap.org/data/2.5/weather"

    params = {
        'q': city_name,
        'appid': API_KEY,
        'units': 'metric'
    }

    response = requests.get(BASE_URL, params=params)

    if response.status_code == 200:
        data = response.json()
        print(f"\n📍 Weather in {data['name']}, {data['sys']['country']}")
        print(f"🌡 Temperature: {data['main']['temp']} °C")
        print(f"🌤 Condition: {data['weather'][0]['description']}")
        print(f"💧 Humidity: {data['main']['humidity']}%")
        print(f"💨 Wind Speed: {data['wind']['speed']} m/s\n")
    else:
        print("\n❌ City not found or API error!")

# --- Run Program ---
if __name__ == "__main__":
   city = input("Enter city (e.g., Gaya,IN): ")
   get_weather(city)

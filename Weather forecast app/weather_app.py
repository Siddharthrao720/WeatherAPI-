import requests

API_KEY = "53bac986e1bb534e9a11b1f75fc73fcf"
BASE_URL = "http://api.openweathermap.org/data/2.5/weather"

def get_weather(city_name):
    # 1. API Request: Construct the URL
    url = f"{BASE_URL}?q={city_name}&appid={API_KEY}&units=metric"

    # 2. Fetch the data
    response = requests.get(url)

    # 3. Handle Errors (e.g., city not found)
    if response.status_code != 200:
        return f"Error: Could not retrieve data for {city_name}. Status Code: {response.status_code}"

    # 4. Data Extraction/Parsing (DSA: Dictionary/Hash Map traversal)
    data = response.json()

    # Extracting data using dictionary keys
    temperature = data['main']['temp']
    description = data['weather'][0]['description']
    humidity = data['main']['humidity']

    # 5. Data Structure/Display
    weather_report = {
        "City": city_name.capitalize(),
        "Temperature": f"{temperature}°C",
        "Description": description.capitalize(),
        "Humidity": f"{humidity}%"
    }

    return weather_report

# Main part of the program
city = input("Enter a city name: ")
report = get_weather(city)

# Simple Output
if isinstance(report, dict):
    print("\n*** SIMPLE WEATHER FORECAST ***")
    for key, value in report.items():
        print(f"**{key}:** {value}")
else:
    print(report)
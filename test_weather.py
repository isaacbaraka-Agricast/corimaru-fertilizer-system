import requests

# Bugesera District approximate coordinates
latitude = -2.2
longitude = 30.4

url = "https://api.open-meteo.com/v1/forecast"
params = {
    "latitude": latitude,
    "longitude": longitude,
    "daily": "precipitation_sum",
    "past_days": 7,
    "forecast_days": 1,
    "timezone": "Africa/Kigali"
}

response = requests.get(url, params=params)
data = response.json()

print("Full response:")
print(data)

daily_rainfall = data["daily"]["precipitation_sum"]
total_rainfall_last_7_days = sum(daily_rainfall[:-1])  # exclude today, keep last 7 full days

print("\nDaily rainfall (mm) for the last days:", daily_rainfall)
print("Total rainfall over last 7 days (mm):", total_rainfall_last_7_days)
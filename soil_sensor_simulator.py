import requests
import random
import datetime

# ---- SIMULATED IoT SOIL SENSOR ----
# In a real deployment, this code would run on a microcontroller (e.g. ESP32)
# physically connected to a soil pH probe placed in CORIMARU's rice marshland.
# Since no physical sensor hardware is available for this study, this script
# simulates the sensor's behavior: it generates a realistic reading and sends
# it to the system exactly the way the real hardware would, over HTTP.

SERVER_URL = "http://127.0.0.1:5000/api/sensor-data"

def read_soil_ph():
    return round(random.uniform(5.5, 6.1), 2)

def read_soil_moisture():
    return round(random.uniform(60, 85), 1)

reading = {
    "soil_ph": read_soil_ph(),
    "soil_moisture": read_soil_moisture(),
    "recorded_at": datetime.datetime.now().isoformat()
}

print("Simulated sensor reading:", reading)

response = requests.post(SERVER_URL, json=reading, timeout=10)
print("Server response:", response.status_code, response.text)
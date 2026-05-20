import time
import random
import requests
import os

API_URL = os.getenv("API_URL", "http://api:8000/data")

def generate_sensor_data():
    return {
        "device_id": "sensor-001",
        "temperature": round(random.uniform(20.0, 35.0), 2),
        "humidity": round(random.uniform(30.0, 80.0), 2),
        "timestamp": time.time()
    }

def main():
    print("Starting mock sensor...")
    while True:
        data = generate_sensor_data()
        try:
            response = requests.post(API_URL, json=data)
            print(f"Sent: {data} | Status: {response.status_code}")
        except Exception as e:
            print(f"Error sending data: {e}")
        time.sleep(5)

if __name__ == "__main__":
    main()

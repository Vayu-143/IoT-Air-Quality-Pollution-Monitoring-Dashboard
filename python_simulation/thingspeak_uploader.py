import os
import time
import requests
import pandas as pd
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("THINGSPEAK_API_KEY")

# Load your data
df = pd.read_csv("data/air_quality_log.csv")

# Define mappings outside the loop for efficiency
status_map = {
    "Good": 1,
    "Moderate": 2,
    "Poor": 3,
    "Hazardous": 4
}

alert_map = {
    "OFF": 0,
    "ON": 1
}

print("Uploading Data to ThingSpeak...")

for _, row in df.iterrows():
    # Construct the payload correctly
    payload = {
        "api_key": API_KEY,
        "field1": row["AQI"],
        "field2": row["Temperature"],
        "field3": row["Humidity"],
        "field4": status_map[row["Status"]],
        "field5": alert_map[row["Alert"]]
    }

    # Send the request
    response = requests.post(
        "https://api.thingspeak.com/update",
        data=payload
    )

    print(
        f"AQI={row['AQI']} "
        f"Status={row['Status']} "
        f"Response={response.text}"
    )

    # ThingSpeak free tier has a limit of 15 seconds between updates
    time.sleep(15)

print("Upload Complete")
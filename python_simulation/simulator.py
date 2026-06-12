import random
import pandas as pd
from datetime import datetime

def classify_air_quality(aqi):

    if aqi <= 100:
        return "Good"

    elif aqi <= 200:
        return "Moderate"

    elif aqi <= 300:
        return "Poor"

    else:
        return "Hazardous"


records = []

for i in range(100):

    timestamp = datetime.now()

    aqi = random.choice([
    random.randint(50,100),
    random.randint(100,200),
    random.randint(200,300),
    random.randint(300,400)
])

    temperature = round(random.uniform(20, 40), 2)

    humidity = round(random.uniform(30, 90), 2)

    status = classify_air_quality(aqi)

    alert = "ON" if aqi > 250 else "OFF"

    records.append([
        timestamp,
        aqi,
        temperature,
        humidity,
        status,
        alert
    ])

df = pd.DataFrame(
    records,
    columns=[
        "Timestamp",
        "AQI",
        "Temperature",
        "Humidity",
        "Status",
        "Alert"
    ]
)

df.to_csv("data/air_quality_log.csv", index=False)

print("Simulation Completed")
print(df.tail())
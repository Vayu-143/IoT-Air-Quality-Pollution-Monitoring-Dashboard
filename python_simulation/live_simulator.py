# python_simulation/live_simulator.py

import random
import pandas as pd
import time
from datetime import datetime

while True:

    aqi = random.randint(50, 400)
    temp = round(random.uniform(20, 40), 2)
    humidity = round(random.uniform(30, 90), 2)

    status = (
        "Good" if aqi <= 100 else
        "Moderate" if aqi <= 200 else
        "Poor" if aqi <= 300 else
        "Hazardous"
    )

    alert = "ON" if aqi > 250 else "OFF"

    row = pd.DataFrame([{
        "Timestamp": datetime.now(),
        "AQI": aqi,
        "Temperature": temp,
        "Humidity": humidity,
        "Status": status,
        "Alert": alert
    }])

    row.to_csv(
        "data/air_quality_log.csv",
        mode="a",
        header=False,
        index=False
    )

    print("New Data Added:", aqi)

    time.sleep(5)
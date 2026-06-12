import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("data/air_quality_log.csv")

# AQI Chart

plt.figure(figsize=(10,5))

plt.plot(df["AQI"])

plt.title("AQI Trend")

plt.xlabel("Samples")

plt.ylabel("AQI")

plt.grid(True)

plt.savefig("outputs/aqi_chart.png")

plt.close()


# Temperature Chart

plt.figure(figsize=(10,5))

plt.plot(df["Temperature"])

plt.title("Temperature Trend")

plt.xlabel("Samples")

plt.ylabel("Temperature")

plt.grid(True)

plt.savefig("outputs/temp_chart.png")

plt.close()


# Humidity Chart

plt.figure(figsize=(10,5))

plt.plot(df["Humidity"])

plt.title("Humidity Trend")

plt.xlabel("Samples")

plt.ylabel("Humidity")

plt.grid(True)

plt.savefig("outputs/humidity_chart.png")

plt.close()

print("Charts Generated Successfully")
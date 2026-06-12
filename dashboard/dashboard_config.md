import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("data/air_quality_log.csv")

plt.figure(figsize=(10,5))
plt.plot(df["AQI"])
plt.title("AQI Trend")
plt.xlabel("Samples")
plt.ylabel("AQI")
plt.grid()

plt.savefig("outputs/aqi_chart.png")
plt.show()
import pandas as pd

df = pd.read_csv("data/air_quality_log.csv")

report = []

report.append("AIR QUALITY REPORT")
report.append("="*50)

for _, row in df.tail(10).iterrows():

    report.append(
        f"{row['Timestamp']} | AQI:{row['AQI']} | "
        f"Temp:{row['Temperature']} | "
        f"Humidity:{row['Humidity']} | "
        f"Status:{row['Status']}"
    )

with open("reports/report.txt","w") as f:
    f.write("\n".join(report))

print("Report Generated")
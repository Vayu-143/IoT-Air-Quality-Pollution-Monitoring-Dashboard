import streamlit as st
import pandas as pd
import datetime
import plotly.graph_objects as go
from streamlit_autorefresh import st_autorefresh

# ==================================================
# PAGE CONFIG
# ==================================================

st.set_page_config(
    page_title="IoT Air Quality Dashboard",
    page_icon="🌍",
    layout="wide"
)

# ==================================================
# AUTO REFRESH
# ==================================================

st_autorefresh(
    interval=5000,
    key="air_quality_refresh"
)

# ==================================================
# LOAD DATA
# ==================================================

try:
    df = pd.read_csv("data/air_quality_log.csv")

except FileNotFoundError:

    st.error("air_quality_log.csv not found")
    st.stop()

if df.empty:
    st.warning("No sensor data available")
    st.stop()

latest = df.iloc[-1]

aqi = float(latest["AQI"])
temp = float(latest["Temperature"])
humidity = float(latest["Humidity"])
status = str(latest["Status"])
alert = str(latest["Alert"])

# ==================================================
# HEADER
# ==================================================

st.title("🌍 IoT Air Quality Monitoring Dashboard")

st.caption(
    f"Last Refresh: {datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')}"
)

st.divider()

# ==================================================
# KPI CARDS
# ==================================================

col1, col2, col3 = st.columns(3)

with col1:
    st.metric(
        label="AQI",
        value=int(aqi)
    )

with col2:
    st.metric(
        label="Temperature (°C)",
        value=round(temp, 2)
    )

with col3:
    st.metric(
        label="Humidity (%)",
        value=round(humidity, 2)
    )

# ==================================================
# GAUGES
# ==================================================

st.divider()

st.subheader("📡 Live Sensor Gauges")

fig_aqi = go.Figure(
    go.Indicator(
        mode="gauge+number",
        value=aqi,
        title={"text": "AQI"},
        gauge={
            "axis": {"range": [0, 500]},
            "bar": {"color": "white"},
            "steps": [
                {"range": [0, 100], "color": "green"},
                {"range": [100, 200], "color": "yellow"},
                {"range": [200, 300], "color": "orange"},
                {"range": [300, 500], "color": "red"}
            ]
        }
    )
)

fig_temp = go.Figure(
    go.Indicator(
        mode="gauge+number",
        value=temp,
        title={"text": "Temperature °C"},
        gauge={
            "axis": {"range": [0, 50]},
            "bar": {"color": "white"},
            "steps": [
                {"range": [0, 20], "color": "lightblue"},
                {"range": [20, 35], "color": "green"},
                {"range": [35, 50], "color": "red"}
            ]
        }
    )
)

fig_humidity = go.Figure(
    go.Indicator(
        mode="gauge+number",
        value=humidity,
        title={"text": "Humidity %"},
        gauge={
            "axis": {"range": [0, 100]},
            "bar": {"color": "white"},
            "steps": [
                {"range": [0, 30], "color": "orange"},
                {"range": [30, 70], "color": "green"},
                {"range": [70, 100], "color": "blue"}
            ]
        }
    )
)

g1, g2, g3 = st.columns(3)

with g1:
    st.plotly_chart(fig_aqi, use_container_width=True)

with g2:
    st.plotly_chart(fig_temp, use_container_width=True)

with g3:
    st.plotly_chart(fig_humidity, use_container_width=True)

# ==================================================
# POLLUTION STATUS
# ==================================================

st.divider()

st.subheader("🏭 Pollution Classification")

status_icon = {
    "Good": "🟢",
    "Moderate": "🟡",
    "Poor": "🟠",
    "Hazardous": "🔴"
}

st.markdown(
    f"## {status_icon.get(status,'⚪')} {status}"
)

# ==================================================
# ALERT STATUS
# ==================================================

st.subheader("🚨 Alert Status")

if alert.upper() == "ON":

    st.error(
        "Hazardous Air Quality Detected"
    )

else:

    st.success(
        "Air Quality Within Safe Limits"
    )

# ==================================================
# AQI STATISTICS
# ==================================================

st.divider()

st.subheader("📊 AQI Statistics")

s1, s2, s3 = st.columns(3)

with s1:
    st.metric(
        "Maximum AQI",
        int(df["AQI"].max())
    )

with s2:
    st.metric(
        "Minimum AQI",
        int(df["AQI"].min())
    )

with s3:
    st.metric(
        "Average AQI",
        round(df["AQI"].mean(), 2)
    )

# ==================================================
# AQI CLASSIFICATION TABLE
# ==================================================

st.divider()

st.subheader("AQI Reference Table")

aqi_table = pd.DataFrame({
    "AQI Range": [
        "0 - 100",
        "101 - 200",
        "201 - 300",
        "301+"
    ],
    "Category": [
        "Good",
        "Moderate",
        "Poor",
        "Hazardous"
    ]
})

st.table(aqi_table)

# ==================================================
# CLOUD DASHBOARD
# ==================================================

st.divider()

st.subheader("☁ ThingSpeak Cloud Integration")

st.info(
    """
    Cloud Platform : ThingSpeak

    Channel ID : 3406614

    Data Synchronization:
    Python Simulation → ThingSpeak → Dashboard
    """
)

# ==================================================
# CHARTS
# ==================================================

st.divider()

st.subheader("📈 AQI Trend")

st.line_chart(df["AQI"])

st.subheader("🌡 Temperature Trend")

st.line_chart(df["Temperature"])

st.subheader("💧 Humidity Trend")

st.line_chart(df["Humidity"])

# ==================================================
# SENSOR DATA TABLE
# ==================================================

st.divider()

st.subheader("📄 Sensor Logs")

st.dataframe(
    df,
    use_container_width=True
)

# ==================================================
# DOWNLOAD REPORT
# ==================================================

st.divider()

csv = df.to_csv(index=False)

st.download_button(
    label="📥 Download Air Quality Report",
    data=csv,
    file_name="air_quality_report.csv",
    mime="text/csv"
)

# ==================================================
# PROJECT INFO
# ==================================================

st.divider()

st.success(
    """
    IoT-Based Air Quality & Pollution Monitoring Dashboard

    Technologies:
    • Python
    • Streamlit
    • Plotly
    • ESP32
    • MQ135
    • DHT11
    • ThingSpeak Cloud

    Features:
    • Real-Time Monitoring
    • AQI Classification
    • Alert System
    • Cloud Integration
    • Report Generation
    • Data Visualization
    """
)
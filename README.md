# 🌍 IoT Air Quality Pollution Monitoring Dashboard

An end-to-end IoT-based Air Quality Monitoring System that collects environmental data, simulates real-time sensor readings, stores data in the cloud using ThingSpeak, and visualizes insights through an interactive Streamlit dashboard.

The project demonstrates how IoT, Cloud Computing, Data Logging, and Dashboard Analytics can be integrated to build a real-time environmental monitoring solution.

---

## 🚀 Live Demo

### Streamlit Dashboard
https://iot-air-quality-pollution-monitoring-dashboard-ethxlfgunvmx43s.streamlit.app/

### GitHub Repository
https://github.com/Vayu-143/IoT-Air-Quality-Pollution-Monitoring-Dashboard

---

## 📌 Project Overview

The system continuously monitors:

- Air Quality Index (AQI)
- Temperature
- Humidity
- Pollution Status
- Alert Status

Collected data is:

1. Generated through IoT simulation
2. Logged into CSV files
3. Sent to ThingSpeak Cloud
4. Visualized using Streamlit Dashboard
5. Used for alert generation and status indication

---

## 🏗️ System Architecture

![Architecture](images/architecture.png)

### Data Flow

```text
DHT22 Sensor
      │
      ▼
    ESP32
      │
      ▼
Python Simulation
      │
      ▼
CSV Data Logger
      │
      ▼
ThingSpeak Cloud
      │
      ▼
Streamlit Dashboard
```

---

## ⚙️ Hardware Components

| Component | Purpose |
|------------|----------|
| ESP32 | Main Controller |
| DHT22 | Temperature & Humidity Sensor |
| MQ135 (Simulated) | Air Quality Sensor |
| Green LED | Good Air Quality Indicator |
| Yellow LED | Moderate Air Quality Indicator |
| Red LED | Hazardous Air Quality Indicator |
| Buzzer | Alert Notification |
| ThingSpeak | Cloud Data Storage |
| Streamlit | Dashboard Visualization |

---

## 🔌 Circuit Diagram

![Circuit Diagram](images/circuit_diagram.png)

### ESP32 Connections

| Device | ESP32 Pin |
|----------|----------|
| DHT22 Data | GPIO 15 |
| Green LED | GPIO 25 |
| Yellow LED | GPIO 26 |
| Red LED | GPIO 27 |
| Buzzer | GPIO 18 |
| DHT22 VCC | 3.3V |
| DHT22 GND | GND |

---

## 📊 Dashboard Preview

![Dashboard](images/dashboard.png)

### Dashboard Features

✅ Real-Time AQI Monitoring

✅ Temperature Monitoring

✅ Humidity Monitoring

✅ AQI Gauge Widget

✅ Temperature Gauge Widget

✅ Humidity Gauge Widget

✅ Pollution Classification

✅ Sensor Data Logs

✅ CSV Report Download

✅ Manual Data Refresh

✅ Cloud Integration

---

## ☁️ ThingSpeak Cloud Dashboard

![ThingSpeak Dashboard](images/thingspeak_dashboard.png)

### Cloud Fields

| Field | Parameter |
|---------|------------|
| Field 1 | AQI |
| Field 2 | Temperature |
| Field 3 | Humidity |
| Field 4 | Pollution Status |
| Field 5 | Alert Status |

---

## 🔬 Wokwi Simulation

![Simulation](images/simulation_running.png)

### Simulation Features

- DHT22 Sensor Emulation
- ESP32 Simulation
- LED-Based Air Quality Alerts
- Buzzer Warning System
- Serial Monitoring
- Real-Time Temperature & Humidity Monitoring

---

## 📁 Project Structure

```text
IoT-Air-Quality-Pollution-Monitoring-Dashboard
│
├── arduino_code/
│   └── air_quality_monitor.ino
│
├── dashboard/
│   └── dashboard_config.md
│
├── data/
│   └── air_quality_log.csv
│
├── docs/
│
├── images/
│   ├── architecture.png
│   ├── dashboard.png
│   ├── circuit_diagram.png
│   ├── simulation_running.png
│   └── thingspeak_dashboard.png
│
├── outputs/
│
├── python_simulation/
│   ├── simulator.py
│   └── dashboard.py
│
├── main.py
├── requirements.txt
├── README.md
└── .gitignore
```

---

## 🛠️ Technologies Used

### Hardware
- ESP32
- DHT22
- LEDs
- Buzzer

### Software
- Python
- Streamlit
- Pandas
- NumPy
- Plotly
- Matplotlib

### Cloud Platform
- ThingSpeak

### Simulation
- Wokwi

### Version Control
- Git
- GitHub

---

## 📦 Installation

### Clone Repository

```bash
git clone https://github.com/Vayu-143/IoT-Air-Quality-Pollution-Monitoring-Dashboard.git

cd IoT-Air-Quality-Pollution-Monitoring-Dashboard
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

### Run Dashboard

```bash
streamlit run main.py
```

---

## 📈 Future Improvements

- Live ESP32 Hardware Integration
- MQTT Communication
- Mobile Application
- Email Alerts
- SMS Notifications
- AI-Based AQI Prediction
- Historical Trend Analysis
- Multi-Sensor Support

---

## 🎯 Learning Outcomes

- Internet of Things (IoT)
- Sensor Integration
- ESP32 Programming
- Cloud Data Logging
- Dashboard Development
- Data Visualization
- Python Automation
- Git & GitHub Deployment

---

## 👨‍💻 Author

### Vayunandan Mishra

B.E Student | IoT & Software Development Enthusiast

GitHub Profile:
https://github.com/Vayu-143

---

## ⭐ Support

If you found this project useful:

⭐ Star the repository

🍴 Fork the project

📢 Share with others

---

## 📜 License

This project is developed for educational and academic purposes.
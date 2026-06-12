                 ┌─────────────────┐
                 │    DHT22        │
                 │ Temperature     │
                 │ Humidity Sensor │
                 └────────┬────────┘
                          │
                          │
                          ▼

                ┌──────────────────┐
                │      ESP32       │
                │ Data Collection  │
                │ Processing Unit  │
                └───────┬──────────┘
                        │
        ┌───────────────┼────────────────┐
        │               │                │
        ▼               ▼                ▼

 ┌───────────┐   ┌───────────┐   ┌───────────┐
 │ Green LED │   │ Yellow LED│   │  Red LED  │
 │ Good AQI  │   │ Moderate  │   │ Hazardous │
 └───────────┘   └───────────┘   └───────────┘

                        │
                        ▼

                 ┌───────────┐
                 │  Buzzer   │
                 │  Alert    │
                 └───────────┘

                        │
                        ▼

                ┌─────────────────┐
                │    Wi-Fi /      │
                │ Internet Layer  │
                └────────┬────────┘
                         │
                         ▼

                ┌─────────────────┐
                │   ThingSpeak    │
                │ Cloud Platform  │
                └────────┬────────┘
                         │
                         ▼

             ┌────────────────────────┐
             │ Python Data Processing │
             │ CSV Logging            │
             │ AQI Classification     │
             └───────────┬────────────┘
                         │
                         ▼

          ┌──────────────────────────────┐
          │ Streamlit Dashboard          │
          │                              │
          │ AQI Gauge                    │
          │ Temperature Gauge            │
          │ Humidity Gauge               │
          │ Live Charts                  │
          │ Alert Notifications          │
          │ Download Reports             │
          └──────────────┬───────────────┘
                         │
                         ▼

             ┌────────────────────┐
             │ End User / Admin   │
             │ Monitoring System  │
             └────────────────────┘
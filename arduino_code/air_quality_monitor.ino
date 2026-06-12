#include <WiFi.h>
#include <HTTPClient.h>
#include <DHT.h>

#define MQ135_PIN 34
#define DHTPIN 4
#define DHTTYPE DHT11

#define BUZZER 18
#define GREEN_LED 25
#define YELLOW_LED 26
#define RED_LED 27

DHT dht(DHTPIN, DHTTYPE);

const char* ssid = "YOUR_WIFI";
const char* password = "YOUR_PASSWORD";

String apiKey = "W5X2CMI7MSYD7SN8";

String classifyAQI(int aqi)
{
  if(aqi <= 100)
    return "Good";

  if(aqi <= 200)
    return "Moderate";

  if(aqi <= 300)
    return "Poor";

  return "Hazardous";
}

void setup()
{
  Serial.begin(115200);

  pinMode(BUZZER, OUTPUT);
  pinMode(GREEN_LED, OUTPUT);
  pinMode(YELLOW_LED, OUTPUT);
  pinMode(RED_LED, OUTPUT);

  dht.begin();

  WiFi.begin(ssid,password);

  while(WiFi.status()!=WL_CONNECTED)
  {
    delay(500);
  }
}

void loop()
{
  int mqValue = analogRead(MQ135_PIN);

  float temp = dht.readTemperature();
  float hum = dht.readHumidity();

  String status = classifyAQI(mqValue);

  digitalWrite(GREEN_LED, LOW);
  digitalWrite(YELLOW_LED, LOW);
  digitalWrite(RED_LED, LOW);

  if(status=="Good")
    digitalWrite(GREEN_LED,HIGH);

  else if(status=="Moderate")
    digitalWrite(YELLOW_LED,HIGH);

  else
  {
    digitalWrite(RED_LED,HIGH);
    tone(BUZZER,1000,1000);
  }

  Serial.println("----------------");
  Serial.print("AQI:");
  Serial.println(mqValue);

  Serial.print("Temperature:");
  Serial.println(temp);

  Serial.print("Humidity:");
  Serial.println(hum);

  Serial.print("Status:");
  Serial.println(status);

  if(WiFi.status()==WL_CONNECTED)
  {
      HTTPClient http;

      String url =
      "http://api.thingspeak.com/update?api_key="+apiKey+
      "&field1="+String(mqValue)+
      "&field2="+String(temp)+
      "&field3="+String(hum);

      http.begin(url);
      http.GET();
      http.end();
  }

  delay(15000);
}
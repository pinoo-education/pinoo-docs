---
icon: material/cloud-upload
---

# Let's Show Temperature and Humidity on iot.pinoo.io

In this document, we'll show the data from the temperature and humidity sensor connected to our Pinoo board on iot.pinoo.io.



## What Is a Temperature and Humidity Sensor?

Temperature and humidity sensors are electronic devices that measure the temperature and humidity levels of a room or place. These sensors usually send data to devices as digital or analog signals and make it possible to monitor the environment. They are widely used in many applications, especially climate monitoring, weather stations and greenhouse automation.



**Step 1: Connect the Module**

Let's plug the temperature and humidity sensor into **Port 1** of the Pinoo ESP32. (Port 1, 2, 3, 4, 6, 7 or 8 also works; then change `DOOR1` in the code.)

!!! info "Pinoo SDK required"
    The code uses the Pinoo SDK. If it isn't installed, follow the steps on the [Arduino IDE setup](../quick-start/install.md) page.

**Step 2: Upload the Code**

Let's paste the code below into Arduino IDE. In the top three lines, write your Wi-Fi name, your Wi-Fi password and the **TOKEN** of your device on iot.pinoo.io. Then upload the code to the board.

!!! warning "Before uploading: Huge APP"
    The Wi-Fi and iot.pinoo.io libraries are big, so the code barely fits in the default space. In Arduino IDE, open the **Tools > Partition Scheme** menu and choose **Huge APP (3MB No OTA/1MB SPIFFS)**. If you don't, you may get a "Sketch too big" error.

The board sends the values it measures to iot.pinoo.io every 2 seconds. The names of the data it sends (data keys) are `sicaklik` (temperature) and `nem` (humidity). We'll use these names on the dashboard.

```arduino
#include <Pinoo.h>
#include <WiFi.h>
#include <Arduino_MQTT_Client.h>
#include <ThingsBoard.h>

// ---- Change these three lines to your own details ----
const char* WIFI_ADI   = "Your Wi-Fi Name";
const char* WIFI_SIFRE = "Your Wi-Fi Password";
const char* TOKEN      = "Device Token";   // access token of your device on iot.pinoo.io
// ---------------------------------------------------

const char* SUNUCU = "iot.pinoo.io";
const uint16_t PORT = 1883;
const unsigned long GONDERME_ARALIGI = 2000;  // milliseconds

Pinoo_TempHumidity dht(DOOR1);   // Temperature-humidity sensor on Port 1

WiFiClient wifiIstemcisi;
Arduino_MQTT_Client mqttIstemcisi(wifiIstemcisi);
ThingsBoard tb(mqttIstemcisi);

unsigned long sonGonderim = 0;

void wifiyeBaglan() {
  Serial.print("Connecting to Wi-Fi");
  WiFi.begin(WIFI_ADI, WIFI_SIFRE);
  while (WiFi.status() != WL_CONNECTED) {
    delay(500);
    Serial.print(".");
  }
  Serial.println(" connected!");
}

bool sunucuyaBaglan() {
  Serial.println("Connecting to iot.pinoo.io...");
  if (!tb.connect(SUNUCU, TOKEN, PORT)) {
    Serial.println("Could not connect. Check the TOKEN.");
    return false;
  }
  Serial.println("Connected to iot.pinoo.io!");
  return true;
}

void setup() {
  Serial.begin(115200);
  dht.begin();
  wifiyeBaglan();
}

void loop() {
  // If the connection dropped, reconnect
  if (WiFi.status() != WL_CONNECTED) {
    wifiyeBaglan();
    return;
  }
  if (!tb.connected() && !sunucuyaBaglan()) {
    delay(3000);
    return;
  }
  tb.loop();

  // Measure and send every 2 seconds
  if (millis() - sonGonderim < GONDERME_ARALIGI) return;
  sonGonderim = millis();

  if (!dht.read()) {
    Serial.println("Could not read the sensor, check the cable.");
    return;
  }
  float sicaklik = dht.getTemperature();
  float nem = dht.getHumidity();
  Serial.print("Temperature: ");
  Serial.print(sicaklik);
  Serial.print(" °C   Humidity (%): ");
  Serial.println(nem);
  tb.sendTelemetryData("sicaklik", sicaklik);
  tb.sendTelemetryData("nem", nem);
}
```

If you open the Serial Monitor at **115200** baud, you can see the connection steps and the measured values.

**Step 3: Show the Value on the Dashboard**

If you open the Serial Monitor at **115200** baud, you can see the connection steps and the measured values.

**Step 3: Show the Value on the Dashboard**

Let's press the “Edit Mode” button and then the ”Add widget” button. In the Cards section, choose the “Simple value and chart card” widget.

![](../assets/image-48.png){ loading=lazy }

![](../assets/image-50.png){ loading=lazy }

![](../assets/image-51.png){ loading=lazy }

Let's make these settings for temperature.

![](../assets/image-52.png){ loading=lazy }

Let's make these settings for humidity.

When we press Save, if you see the values live, you're done!

---
icon: material/cloud-upload
---

# Let's Show Soil Moisture on iot.pinoo.io

In this document, we'll show the data from the soil moisture sensor connected to our Pinoo board on iot.pinoo.io.



## **What Is a Soil Moisture Sensor?**

A soil moisture sensor is a device used to measure the moisture level where plants grow. It is usually used in gardening and farming. These sensors detect the amount of water in the soil and provide the data as digital or analog signals. This data helps decide when plants need watering and helps save water. It can easily be integrated with IoT platforms like the Pinoo board, which makes remote monitoring and control possible.



**Step 1: Connect the Module**

Let's plug the soil moisture sensor into **Port 9** of the Pinoo ESP32. (Port 5, 8 or 9 also works; then change `DOOR9` in the code.)

!!! info "Pinoo SDK required"
    The code uses the Pinoo SDK. If it isn't installed, follow the steps on the [Arduino IDE setup](../quick-start/install.md) page.

**Step 2: Upload the Code**

Let's paste the code below into Arduino IDE. In the top three lines, write your Wi-Fi name, your Wi-Fi password and the **TOKEN** of your device on iot.pinoo.io. Then upload the code to the board.

!!! warning "Before uploading: Huge APP"
    The Wi-Fi and iot.pinoo.io libraries are big, so the code barely fits in the default space. In Arduino IDE, open the **Tools > Partition Scheme** menu and choose **Huge APP (3MB No OTA/1MB SPIFFS)**. If you don't, you may get a "Sketch too big" error.

The board sends the value it measures to iot.pinoo.io every 2 seconds. The name of the data it sends (data key) is `toprakNem`. We'll use this name on the dashboard.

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

Pinoo_SoilMoisture nemSensoru(DOOR9);   // Soil moisture sensor on Port 9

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
  nemSensoru.begin();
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

  int toprakNem = nemSensoru.getMoisturePercentage();  // 0 = dry, 100 = very wet
  Serial.print("Soil moisture (%): ");
  Serial.println(toprakNem);
  tb.sendTelemetryData("toprakNem", toprakNem);
}
```

If you open the Serial Monitor at **115200** baud, you can see the connection steps and the measured values.

**Step 3: Show the Value on the Dashboard**

If you open the Serial Monitor at **115200** baud, you can see the connection steps and the measured values.

**Step 3: Show the Value on the Dashboard**

Let's press the “Edit Mode” button and then the ”Add widget” button. In the Cards section, choose the “Simple value and chart card” widget.

![](../assets/image-42.png){ width="224" loading=lazy }

![](../assets/image-43.png){ width="226" loading=lazy }

![](../assets/image-44.png){ loading=lazy }

Let's make the settings. Then press the “Add” button.

When we press Save, if you see the values live, you're done!

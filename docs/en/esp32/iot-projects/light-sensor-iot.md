---
icon: material/cloud-upload
---

# Let's Show the Light Level on iot.pinoo.io

In this document, we'll show the data from the LDR light sensor connected to our Pinoo board on iot.pinoo.io.



## What Is an LDR Sensor?

An LDR (Light Dependent Resistor) sensor is an electronic part whose resistance changes with the light level. When more light falls on it, its resistance goes down; when less light falls on it, its resistance goes up. This makes LDR sensors ideal for detecting the light level around them. LDR sensors are often used in automatic lighting systems, smart devices and many kinds of measuring applications.

**Step 1: Connecting the Module**

Let's connect the light sensor (LDR) to **Port 5** of the Pinoo ESP32. (Port 5, 8 or 9 also works; then change `DOOR5` in the code.)

!!! info "Pinoo SDK required"
    The code uses the Pinoo SDK. If it isn't installed, follow the steps on the [Arduino IDE installation](../quick-start/install.md) page.

**Step 2: Uploading the Code**

Let's paste the code below into Arduino IDE. In the top three lines, write your Wi-Fi name, your Wi-Fi password and the **TOKEN** of your device on iot.pinoo.io. Then let's upload the code to the board.

!!! warning "Before uploading: Huge APP"
    The Wi-Fi and iot.pinoo.io libraries are large, so the code barely fits in the default space. In Arduino IDE, choose **Huge APP (3MB No OTA/1MB SPIFFS)** from the **Tools > Partition Scheme** menu. If you don't, you may get a "Sketch too big" error.

The board sends the value it measures to iot.pinoo.io every 2 seconds. The name of the data that is sent (data key) is `isikSiddeti`. We'll use this name on the dashboard.

```arduino
#include <Pinoo.h>
#include <WiFi.h>
#include <Arduino_MQTT_Client.h>
#include <ThingsBoard.h>

// ---- Replace these three lines with your own details ----
const char* WIFI_ADI   = "Your Wi-Fi name";
const char* WIFI_SIFRE = "Your Wi-Fi password";
const char* TOKEN      = "Device Token";   // the access token of your device on iot.pinoo.io
// ---------------------------------------------------

const char* SUNUCU = "iot.pinoo.io";
const uint16_t PORT = 1883;
const unsigned long GONDERME_ARALIGI = 2000;  // milliseconds

Pinoo_Ldr isikSensoru(DOOR5);   // Light sensor on Port 5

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
  isikSensoru.begin();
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

  int isikSiddeti = isikSensoru.getLightPercentage();  // between 0 and 100
  Serial.print("Light level: %");
  Serial.println(isikSiddeti);
  tb.sendTelemetryData("isikSiddeti", isikSiddeti);
}
```

If you open the Serial Monitor at **115200** baud, you can see the connection steps and the measured values.

**Step 3: Showing the Value on the Dashboard**

If you open the Serial Monitor at **115200** baud, you can see the connection steps and the measured values.

**Step 3: Showing the Value on the Dashboard**

Let's press the “Edit Mode” button and then the ”Add widget” button. From the Cards section, let's choose the “Simple value and chart card” widget.

![](../assets/image-42.png){ width="224" loading=lazy }

![](../assets/image-43.png){ width="226" loading=lazy }

![](../assets/image-54.png){ loading=lazy }

On the screen that appears, choose the device you created, change the “Data key” field to “isikSiddeti” and press Add. You can customize it if you like.

![](../assets/image-55.png){ loading=lazy }

When we press Save, if you see the values live, you're done.

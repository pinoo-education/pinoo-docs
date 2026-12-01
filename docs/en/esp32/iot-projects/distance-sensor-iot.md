---
icon: material/cloud-upload
---

# Let's Show the Distance on iot.pinoo.io

In this document, we'll show the data from the distance sensor connected to our Pinoo board on iot.pinoo.io.

## What Is an Ultrasonic Distance Sensor?

Ultrasonic distance sensors are devices that measure the distance to an object using sound waves. They work by sending sound waves toward an object and measuring how these waves bounce off the object and come back. The time it takes for the waves to return is used to calculate the distance. These sensors are widely used in robotics, automation systems and obstacle detection.



**Step 1: Connecting the Module**

Let's connect the ultrasonic distance sensor to **Port 3** of the Pinoo ESP32. (Port 3, 4 or 8 also works; then change `DOOR3` in the code.)

!!! info "Pinoo SDK required"
    The code uses the Pinoo SDK. If it isn't installed, follow the steps on the [Arduino IDE installation](../quick-start/install.md) page.

**Step 2: Uploading the Code**

Let's paste the code below into Arduino IDE. In the top three lines, write your Wi-Fi name, your Wi-Fi password and the **TOKEN** of your device on iot.pinoo.io. Then let's upload the code to the board.

!!! warning "Before uploading: Huge APP"
    The Wi-Fi and iot.pinoo.io libraries are large, so the code barely fits in the default space. In Arduino IDE, choose **Huge APP (3MB No OTA/1MB SPIFFS)** from the **Tools > Partition Scheme** menu. If you don't, you may get a "Sketch too big" error.

The board sends the value it measures to iot.pinoo.io every second. The name of the data that is sent (data key) is `mesafe`. We'll use this name on the dashboard.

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
const unsigned long GONDERME_ARALIGI = 1000;  // milliseconds

Pinoo_DistanceSensor mesafeSensoru(DOOR3);   // Distance sensor on Port 3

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
  mesafeSensoru.begin();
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

  // Measure and send every 1 second
  if (millis() - sonGonderim < GONDERME_ARALIGI) return;
  sonGonderim = millis();

  float mesafe = mesafeSensoru.getDistance();  // centimeters
  if (mesafe < 0) {
    Serial.println("No reading: nothing in front of the sensor, or it's too far away.");
    return;
  }
  Serial.print("Distance: ");
  Serial.print(mesafe);
  Serial.println(" cm");
  tb.sendTelemetryData("mesafe", mesafe);
}
```

If you open the Serial Monitor at **115200** baud, you can see the connection steps and the measured values.

**Step 3: Showing the Value on the Dashboard**

If you open the Serial Monitor at **115200** baud, you can see the connection steps and the measured values.

**Step 3: Showing the Value on the Dashboard**

Let's press the “Edit Mode” button and then the ”Add widget” button. From the Cards section, let's choose the “Simple value and chart card” widget.

![](../assets/image-35.png){ width="224" loading=lazy }

![](../assets/image-37.png){ width="226" loading=lazy }

Let's make the settings. Then let's press the “Add” button.

![](../assets/image-38.png){ loading=lazy }

When we press Save, if you see the values live, you're done.

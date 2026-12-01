---
icon: material/cloud-upload
---

# Let's Send Data to iot.pinoo.io with a Button

In this document, we'll show the data from the button connected to our Pinoo board on iot.pinoo.io.



## **What Is a Button?**

A button is a simple switch used to start or stop the current in an electric circuit. Usually, when you press it, it connects two contact points, completing or breaking the circuit. Buttons are used a lot in electronics projects and let the user interact with the circuit through a physical movement.

**Step 1: Connecting the Module**

Let's connect the button module to **Port 2** of the Pinoo ESP32. (Any port from 1 to 9 also works; then change `DOOR2` in the code.)

!!! info "Pinoo SDK required"
    The code uses the Pinoo SDK. If it isn't installed, follow the steps on the [Arduino IDE installation](../quick-start/install.md) page.

**Step 2: Uploading the Code**

Let's paste the code below into Arduino IDE. In the top three lines, write your Wi-Fi name, your Wi-Fi password and the **TOKEN** of your device on iot.pinoo.io. Then let's upload the code to the board.

!!! warning "Before uploading: Huge APP"
    The Wi-Fi and iot.pinoo.io libraries are large, so the code barely fits in the default space. In Arduino IDE, choose **Huge APP (3MB No OTA/1MB SPIFFS)** from the **Tools > Partition Scheme** menu. If you don't, you may get a "Sketch too big" error.

Every time the button state changes (1 when pressed, 0 when released), it is sent to iot.pinoo.io. The name of the data that is sent (data key) is `butonStat`. We'll use this name on the dashboard.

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

Pinoo_Button buton(DOOR2);   // Button on Port 2

int oncekiDurum = -1;  // the last button state that was sent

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
  buton.begin();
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

  // Send right away when the button state changes
  int butonStat = buton.isPressed() ? 1 : 0;  // 1 = pressed, 0 = not pressed
  if (butonStat != oncekiDurum) {
    oncekiDurum = butonStat;
    Serial.print("Button: ");
    Serial.println(butonStat);
    tb.sendTelemetryData("butonStat", butonStat);
  }
  delay(20);
}
```

If you open the Serial Monitor at **115200** baud, you can see the connection steps and the measured values.

**Step 3: Showing the Value on the Dashboard**

If you open the Serial Monitor at **115200** baud, you can see the connection steps and the measured values.

**Step 3: Showing the Value on the Dashboard**

Let's press the “Edit Mode” button and then the ”Add widget” button. From the Cards section, let's choose the “Simple value and chart card” widget.

![](../assets/image-35.png){ width="224" loading=lazy }

![](../assets/image-37.png){ width="226" loading=lazy }

![](../assets/image-40.png){ loading=lazy }

Let's make the settings. Then let's press the “Add” button.

When we press Save, if you see the values live, you're done.

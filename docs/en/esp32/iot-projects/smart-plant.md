---
icon: material/flower
---

# Let's Take Care of Our Plant with Pinoo!

This document explains how to control a plant using the Pinoo board and a few sensors. Our goal is to make plant care and monitoring easier through the IoT platform.

#### What the Modules Do

* **LDR (Port 5):** Used to measure the light level. We can check whether the plant is getting the light it needs.
* **Relay (Port 3):** Turns an electric circuit on and off. It can be used to control the water pump in automatic watering systems.
* **DHT11 Temperature and Humidity Sensor (Port 2):** Measures the temperature and humidity of the room. This way you can make the adjustments needed to give the plant ideal growing conditions.

Using the modules above, you can monitor and control the plant's basic needs.

Let's create a dashboard like the one below on iot.pinoo.io.

![](../assets/image-67.png){ loading=lazy }

In order, let's add

1 Power button from the Buttons tab,

and 3 "Simple value and chart card" widgets from the Cards tab.

For the temperature card,

![](../assets/image-68.png){ loading=lazy }

for the humidity card,

![](../assets/image-69.png){ loading=lazy }

for the light intensity card,

![](../assets/image-70.png){ loading=lazy }

and for the relay card,

![](../assets/image-71.png){ loading=lazy }

let's make these settings.

Then let's paste the code below into Arduino IDE and fill in the device access token and the Wi-Fi details.

!!! warning "Before uploading: Huge APP"
    The Wi-Fi and iot.pinoo.io libraries are big, so the code barely fits in the default space. In Arduino IDE, open the **Tools > Partition Scheme** menu and choose **Huge APP (3MB No OTA/1MB SPIFFS)**. If you don't, you may get a "Sketch too big" error.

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

// Modules
Pinoo_TempHumidity dht(DOOR2);  // Temperature-humidity sensor on Port 2
Pinoo_Led  role(DOOR3);         // Relay on Port 3 (a relay turns on and off just like an LED)
Pinoo_Ldr  isikSensoru(DOOR5);  // Light sensor on Port 5

WiFiClient wifiIstemcisi;
Arduino_MQTT_Client mqttIstemcisi(wifiIstemcisi);
ThingsBoard tb(mqttIstemcisi);

unsigned long sonGonderim = 0;

// The "Relay" button on the dashboard calls this function
RPC_Response roleKontrol(const RPC_Data &veri) {
  bool ac = veri.as<bool>();
  if (ac) role.turnOn(); else role.turnOff();
  Serial.println(ac ? "Relay on" : "Relay off");
  return RPC_Response("status", ac);
}

const std::array<RPC_Callback, 1U> komutlar = {
  RPC_Callback{ "roleKontrol", roleKontrol }
};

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
  tb.RPC_Subscribe(komutlar.cbegin(), komutlar.cend());  // listen for commands from the dashboard
  Serial.println("Connected to iot.pinoo.io!");
  return true;
}

void setup() {
  Serial.begin(115200);
  dht.begin();
  role.begin();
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

  // Measure and send the sensors every 2 seconds
  if (millis() - sonGonderim >= 2000) {
    sonGonderim = millis();

    int isikSiddeti = isikSensoru.readValue();  // raw value between 0 and 1023
    tb.sendTelemetryData("isikSiddeti", isikSiddeti);
    Serial.print("Light: ");
    Serial.print(isikSiddeti);

    if (dht.read()) {
      float sicaklik = dht.getTemperature();
      float nem = dht.getHumidity();
      tb.sendTelemetryData("sicaklik", sicaklik);
      tb.sendTelemetryData("nem", nem);
      Serial.print("   Temperature: ");
      Serial.print(sicaklik);
      Serial.print(" °C   Humidity (%): ");
      Serial.print(nem);
    }
    Serial.println();
  }

  delay(50);
}
```

Let's upload our code.

Once your code is uploaded, you'll be able to read the temperature, humidity and light intensity data on the charts and run the relay with the button.

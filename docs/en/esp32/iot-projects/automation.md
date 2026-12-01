---
icon: material/robot
---

# Let the Light Turn On by Temperature! What Is Automation and How Do You Build It?

Imagine it's a hot summer day. Your room keeps getting warmer. You forgot to open the window or turn on the air conditioner. But a small system in the room measures the temperature and acts on it. When the temperature goes above 30 degrees, it turns the lights off to help you cool down. When the temperature drops, it turns the lights back on. Without you doing anything, the system in your room thinks and works for you. That's **automation**!

### What Is Automation?

Automation is a system that does a job by itself when certain conditions are met, without people having to keep checking it.

* No human help is needed.
* Jobs get done faster, more efficiently and without mistakes.
* It saves energy.
* It saves time and makes jobs easier.

In this article, we'll build an **automation system** using the **Pinoo ESP32 board** and the **temperature-humidity sensor**. Our goal: **If the room temperature is above 30 degrees, the light turns off; if it's below 30 degrees, the light turns on.**

***

### What We Need

* **Pinoo ESP32 board**
* **Temperature-Humidity Sensor Module (DHT11)**
* **LED Module**

Connections:

* **Port 1**: temperature-humidity sensor
* **Port 2**: LED module

***

### Uploading Code to Our Board

Let's paste the code below into Arduino IDE. In the top three lines, write your Wi-Fi name, your Wi-Fi password and the **TOKEN** of your device on iot.pinoo.io. The code uses the Pinoo SDK, so you don't need to install any other library.

The board sends the temperature (`temperature`) and humidity (`humidity`) every 5 seconds. The automation chain looks at the temperature and sends the `setLight` command to the board; the board then turns the LED on or off.

!!! warning "Before uploading: Huge APP"
    The Wi-Fi and iot.pinoo.io libraries are large, so the code barely fits in the default space. In Arduino IDE, choose **Huge APP (3MB No OTA/1MB SPIFFS)** from the **Tools > Partition Scheme** menu. If you don't, you may get a "Sketch too big" error.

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

// Modules
Pinoo_TempHumidity dht(DOOR1);  // Temperature-humidity sensor on Port 1
Pinoo_Led led(DOOR2);           // LED on Port 2

WiFiClient wifiIstemcisi;
Arduino_MQTT_Client mqttIstemcisi(wifiIstemcisi);
ThingsBoard tb(mqttIstemcisi);

bool isikAcik = false;
unsigned long sonOlcum = 0;

// The rule chain (automation) sends this command depending on the temperature:
// setLight(true) -> LED turns on, setLight(false) -> LED turns off
RPC_Response setLight(const RPC_Data &veri) {
  isikAcik = veri.as<bool>();
  if (isikAcik) led.turnOn(); else led.turnOff();
  Serial.println(isikAcik ? "Automation: LED on" : "Automation: LED off");
  tb.sendAttributeData("light", isikAcik);  // report the LED state to the platform
  return RPC_Response("light", isikAcik);
}

const std::array<RPC_Callback, 1U> komutlar = {
  RPC_Callback{ "setLight", setLight }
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
  tb.RPC_Subscribe(komutlar.cbegin(), komutlar.cend());  // listen for commands from the automation
  tb.sendAttributeData("light", isikAcik);
  Serial.println("Connected to iot.pinoo.io!");
  return true;
}

void setup() {
  Serial.begin(115200);
  dht.begin();
  led.begin();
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

  // Send the temperature and humidity every 5 seconds
  if (millis() - sonOlcum >= 5000) {
    sonOlcum = millis();
    if (dht.read()) {
      float sicaklik = dht.getTemperature();
      float nem = dht.getHumidity();
      tb.sendTelemetryData("temperature", sicaklik);
      tb.sendTelemetryData("humidity", nem);
      Serial.print("Temperature: ");
      Serial.print(sicaklik);
      Serial.print(" °C   Humidity: %");
      Serial.println(nem);
    } else {
      Serial.println("Could not read the sensor, check the cable.");
    }
  }

  delay(20);
}
```

### Building the Automation Chain on iot.pinoo.io

1. On iot.pinoo.io, open the **Rule Chains** tab.
2. From the **+** button at the top right, open the **Import rule chain** option.

    ![](../assets/image.png){ loading=lazy }

3. Download the rule chain file from [this link](https://drive.google.com/file/d/1OKPF8rEis2X1jbxAbGlE8KG50An15FdP/view?usp=sharing).
4. Drag the file you downloaded into the window that opens, drop it, and press **Import**.

    ![](../assets/image-1.png){ width="461" loading=lazy }

5. Your automation chain will appear on the screen. If you like, you can change it to suit you (for example, change the 30-degree limit).
6. Press the check mark at the bottom right to save it.

Finally, connect your automation chain from the **Root Rule Chain** and save again.

***

### Result

Our system is ready now! 🎉

* If the room temperature **goes above 30 degrees, the LED will turn off.**
* If the room temperature **drops below 30 degrees, the LED will turn on.**

Even if you do nothing, the light will work by itself according to the temperature of the room. That's exactly what real automation is!

---
icon: material/puzzle
---

# Let's Build a Mixed Project!

Using these modules, we combined what we learned before into a mixed project. By putting the LED, LDR, Relay and Tilt Sensor modules together, we built an automatic control system based on sensor data. This project helped us understand better how the modules work together and how they interact with each other. Applications like this helped us find practical solutions for real-world situations.

#### The Modules We Use and What They Do

* **LED:** Used as a light indicator; it usually turns on or off to show a state.
* **LDR:** A sensor that measures light level. It detects whether the surroundings are bright or dark and sends a signal to the other modules.
* **Relay:** Works like a switch used to control large currents, and turns the devices in the system on and off.
* **Tilt Sensor:** A sensor that detects tilting or movement. It notices when objects move or change position.

The system these modules build together makes it easier to control different devices and lights at home, saves energy and makes your living space safer.

First, let's connect the LED (port 1), LDR (port 5), Relay (port 3) and Tilt Sensor (port 2) modules to our board, on the ports given.

Let's create a dashboard on iot.pinoo.io.

![](../assets/image-72.png){ loading=lazy }

Our dashboard will look like the picture.

In this order,

from the Buttons tab, 2 Power buttons,

from the Cards tab, let's add a "Value and chart card" and a "Simple value and chart card".

Our settings should be like this:

For the LED button,

![](../assets/image-62.png){ loading=lazy }

For the Relay button,

![](../assets/image-64.png){ loading=lazy }

For the light level card,

![](../assets/image-65.png){ loading=lazy }

For the "Is There Motion?" card,

![](../assets/image-66.png){ loading=lazy }

let's make our settings.

Let's paste the code below into the Arduino IDE program and fill in the device access token and the Wi-Fi details.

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
Pinoo_Led  led(DOOR1);          // LED on Port 1
Pinoo_Tilt egimSensoru(DOOR2);  // Tilt sensor on Port 2
Pinoo_Led  role(DOOR3);         // Relay on Port 3 (the relay turns on and off just like an LED)
Pinoo_Ldr  isikSensoru(DOOR5);  // Light sensor on Port 5

WiFiClient wifiIstemcisi;
Arduino_MQTT_Client mqttIstemcisi(wifiIstemcisi);
ThingsBoard tb(mqttIstemcisi);

bool oncekiHareket = false;
unsigned long sonIsikGonderimi = 0;

// The "Relay" button on the dashboard calls this function
RPC_Response roleKontrol(const RPC_Data &veri) {
  bool ac = veri.as<bool>();
  if (ac) role.turnOn(); else role.turnOff();
  Serial.println(ac ? "Relay on" : "Relay off");
  return RPC_Response("status", ac);
}

// The "LED" button on the dashboard calls this function
RPC_Response ledKontrol(const RPC_Data &veri) {
  bool ac = veri.as<bool>();
  if (ac) led.turnOn(); else led.turnOff();
  Serial.println(ac ? "LED on" : "LED off");
  return RPC_Response("ledStatus", ac);
}

const std::array<RPC_Callback, 2U> komutlar = {
  RPC_Callback{ "roleKontrol", roleKontrol },
  RPC_Callback{ "ledKontrol", ledKontrol }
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
  led.begin();
  egimSensoru.begin();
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

  // Send right away when the motion state changes
  bool hareket = egimSensoru.isTilted();
  if (hareket != oncekiHareket) {
    oncekiHareket = hareket;
    tb.sendTelemetryData("hareketVar", hareket);
    Serial.println(hareket ? "Motion detected" : "No motion");
  }

  // Send the light level every 2 seconds
  if (millis() - sonIsikGonderimi >= 2000) {
    sonIsikGonderimi = millis();
    int isikSiddeti = isikSensoru.readValue();  // raw value between 0 and 1023
    tb.sendTelemetryData("isikSiddeti", isikSiddeti);
    Serial.print("Light level: ");
    Serial.println(isikSiddeti);
  }

  delay(50);
}
```

Let's upload the code.

After uploading the code, you can test your home automation;

- :material-arrow-right-circle: [Let's Send a Message from Pinoo to a Phone!](phone-notifications.md)

by following the steps in that document, you can send a notification to your phone when motion is detected,

- :material-arrow-right-circle: [Let's Say 'Hey Google, Turn On the Lamp'! Controlling Pinoo with Google Assistant](google-assistant.md)

and by following the steps in that document, you can control your Pinoo board with Google Assistant.

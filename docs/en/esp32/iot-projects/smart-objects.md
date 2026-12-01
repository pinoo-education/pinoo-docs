---
icon: material/home-automation
---

# Let's Make Things Smart with Pinoo!

Making things smart with Pinoo is quite simple. This ESP32-based platform lets you make your everyday devices programmable through sensors and modules. So how does it work?

## What Is a Relay? What Is It For?

### Think of a Relay as a Switch

A relay is a **switch that can be turned on and off electrically**.<br>
But you don't flip this switch **by hand**: you turn it on **with code or a signal**.

> In other words: “If Pinoo sends power ➝ the relay works ➝ the connected device turns on.”

A relay usually has 3 screw terminals on it:

* **COM (Common)**: The shared input line
* **NO (Normally Open)**: Normally open (works when the circuit is closed)
* **NC (Normally Closed)**: Normally closed (switches off when the circuit is closed)

### What Is It For?

* Turning a lamp on and off
* Running a water pump
* Sounding a siren
* Triggering a boiler remotely

In short: **It lets you control a high-voltage device with a low voltage.**

***

## Let's Control the Relay Through iot.pinoo.io

Now we'll **connect the relay to the internet** with the **Pinoo ESP32 board**<br>
and **turn it on and off remotely through iot.pinoo.io.**

### What You Need

* 1 Pinoo ESP32 board
* 1 relay module
* Connection cables
* Arduino IDE (installed)
* An iot.pinoo.io account

***

## The Pins on the Relay Module and What They Do

#### Load (connection pins for the device to be controlled):

| Pin Name                 | Job                                                            |
| ------------------------ | -------------------------------------------------------------- |
| C **(Common)**           | The shared terminal, where the power comes in                  |
| **NO (Normally Open)**   | Closes when the relay is active (the device is connected here) |
| **NC (Normally Closed)** | Closed while the relay is inactive (usually not used)          |

***

## How Do You Connect the Relay? (Step by Step)

### Plug one end of the cable into the relay and the other end into Port 1.

![](../assets/sema-3.png){ width="375" loading=lazy }

Thanks to this connection, the ESP32 can send an “on/off” signal to the relay.

***

### Relay - Controlled Device Connection

> Example: you want to turn a 220V lamp on and off

#### Safety warning ⚠️

If you're connecting a 220V device, always **use an isolated relay module** and **work under the supervision of an expert**.

| Relay Terminal | Wire Connection                           |
| -------------- | ----------------------------------------- |
| C              | Power wire coming from the power source   |
| **NO**         | Wire going to the lamp                    |

When the relay is powered, the circuit closes → **the lamp lights up**<br>
When the relay is off → **the lamp goes out**

***

### Creating a Dashboard on iot.pinoo.io

1. Go to **iot.pinoo.io** and sign in.
2. Create a device from the **Devices** tab (e.g. Relay Board).
3. Go to the **Dashboards** tab → create a new dashboard.
4. Add a **Switch** widget to the dashboard.

!!! info "Info"

    To create a dashboard, have a look at the [Creating a Dashboard](../../iot/basics/iot-pinoo-io/dashboards.md) guide.

![](../assets/image-91.png){ loading=lazy }

#### Switch Settings:

* **Initial state**: `Turn on`, `Turn off`
* **Method name**: `roleKontrol`
* **Device**: Relay Board (the device you created)
* Press the **Save** button

***

## Code to Upload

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

// Relay on Port 1. A relay turns on and off just like an LED, so it is driven with Pinoo_Led.
Pinoo_Led role(DOOR1);

WiFiClient wifiIstemcisi;
Arduino_MQTT_Client mqttIstemcisi(wifiIstemcisi);
ThingsBoard tb(mqttIstemcisi);

// The Switch on the dashboard calls this function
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
  role.begin();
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

  delay(20);
}
```

***

### Enter Your SSID, Password and Token

Change these fields at the start of the code to your own details:

```arduino
const char* WIFI_ADI   = "your_home_wifi_name";
const char* WIFI_SIFRE = "your_wifi_password";
const char* TOKEN      = "the access token you got from iot.pinoo.io";
```

You can get the token on iot.pinoo.io by clicking your device and choosing **“Copy access token”**.

!!! info "Pinoo SDK required"
    The code uses the Pinoo SDK. If it isn't installed, follow the steps on the [Arduino IDE setup](../quick-start/install.md) page. **Pinoo ESP32** must be selected as the board in Arduino IDE.

***

### Last Step: Upload the Code and Test It

1. Choose the right port in Arduino IDE.
2. Press the **Upload** button.
3. When the board starts, you'll see in the Serial Monitor that the connection is made.
4. Go to your iot.pinoo.io dashboard.
5. **Turn the Switch button on and off.**
6. If the relay makes a “click” and the connected device turns on and off: EVERYTHING WORKS!

***

### Result

So what happened?

* The relay **is connected to the internet**
* It **can be controlled remotely** through iot.pinoo.io
* You **built a bridge** between the real world and the digital world

If you like, you can connect a **lamp**, a **watering system**, a **siren** or another device to the relay and control it remotely.

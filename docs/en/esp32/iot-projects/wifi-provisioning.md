---
icon: material/wifi
---

# Let's Connect Pinoo to the Internet! What Is Provisioning (Wi-Fi Connection)?

## What Are IoT Devices Like? First, Let's Imagine...

Think of a device…<br>
**It listens to its surroundings with sensors**,<br>
But...<br>
**It isn't connected to the internet.**<br>
So it feels things but **can't tell anyone about them.**

This is exactly where **Provisioning** comes in.

***

## What Is Provisioning? (Device Setup)

Provisioning is the process of:

* **Connecting** an IoT device **to the internet**,
* **Registering it to its user**,
* And pointing it to the right **cloud server (for example iot.pinoo.io)**.

It's just like:

> When you set up a new smartwatch for the first time,<br>
> you pair it with your phone, connect it to Wi-Fi and add it to your account.

Now we're going to connect our **Pinoo ESP32 board** to our own internet network<br>
and **introduce it to iot.pinoo.io.**

***

## What Is Our Goal?

In this document:

We'll **connect our Pinoo ESP32 board to the internet**,<br>
**create a device and a dashboard** on iot.pinoo.io,<br>
and when everything is ready, we'll **start sending data** with our board.

***

### 1. Creating a Device on iot.pinoo.io

!!! tip "Did you activate your board with Pinoo Control Center?"

    [Activation](activation.md) already links the board to your iot.pinoo.io account and creates the device for you; the token is written to the board too. You can skip this step and leave the token box empty on the setup page in step 5.

1. Go to iot.pinoo.io.
2. After signing in, click the **“Devices”** tab.
3. Press the **Add new device** button.
4. Give your device a name. (E.g. “Living Room Board”)
5. Once you save it, it will appear in the device list.

!!! info "Info"

    For a detailed guide on creating a device, see the [Creating a Device](../../iot/basics/iot-pinoo-io/devices.md) guide.

Click the device, and on the page that opens:<br>
press the **“Copy access token”** button.<br>
(This is the "password" our board needs to talk to the cloud.)

![](../assets/image-56.png){ loading=lazy }
![](../assets/resim6.png){ loading=lazy }

***

### 2. Creating a Dashboard

The dashboard is where you'll see the data your device sends.

1. On iot.pinoo.io, go to the **“Dashboards”** tab.
2. Create a new dashboard (for example: “Home Monitor”).
3. You can add widgets like **gauges, charts and value cards** to the dashboard.
4. You can link each widget to specific sensor data from your device.

!!! info "Info"

    For a detailed guide on creating a dashboard, see the [Creating a Dashboard](../../iot/basics/iot-pinoo-io/dashboards.md) guide.

***

### 3. Open the Example Code

In this project, **no Wi-Fi name, password or token is written into the code**. The board learns them from your phone the first time it starts. The **SmartProv** library does this; the SmartProv and iot.pinoo.io (ThingsBoard) libraries come with the **Pinoo ESP32 Boards** package, so you don't need to install them separately.

1. In Arduino IDE, select **Pinoo ESP32** as the board.
2. Open the **File > Examples > Pinoo Modules > Pinoo_ESP32 > IoT_Provisioning** example.
3. From the **Tools > Partition Scheme** menu, choose **Huge APP (3MB No OTA/1MB SPIFFS)**.

To make it easy to find your way around, the example is split into **three parts**. In Arduino IDE you'll see them as separate tabs at the top of the window:

| Part | What does it do? |
| --- | --- |
| `IoT_Provisioning.ino` | The main file. It calls the other parts in order. |
| `WifiKurulum` | Sets up Wi-Fi and the token from your phone (SmartProv). |
| `IotBaglanti` | Connects to iot.pinoo.io, sends data and receives commands from the dashboard. |
| `Proje` | The modules and what they do. **For your own project, you only need to change this file.** |

Connections: the **light sensor** goes into **Port 5** and the **LED module** into **Port 1**. The board sends the light level under the name `isikSiddeti`; a button on the dashboard turns the LED on and off with the `ledKontrol` command.

??? tip "If the example isn't in the menu"
    The example comes with the new version of the Pinoo ESP32 Boards package. If you can't see it in the menu, update the package from the Boards Manager. Or open a new sketch, use **New Tab** from the **⋮** menu at the top right to create the files below with the same names, and paste the code into them.

=== "IoT_Provisioning.ino"

    ```arduino title="IoT_Provisioning.ino"
    /**
     * @file IoT_Provisioning.ino
     * @brief Pinoo ESP32 — set up Wi-Fi from your phone and connect to iot.pinoo.io.
     *
     * NO Wi-Fi name, password or token is WRITTEN into the code. On first start the board opens a
     * Wi-Fi network called "Pinoo_XXXX". When you connect to it from your phone, on the page that
     * opens you choose your Wi-Fi and type your password and the access token of your device on
     * iot.pinoo.io. The board saves them and connects by itself on later starts.
     *
     * Kartı Pinoo Kontrol Merkezi ile aktive ettiysen token zaten kartta kayıtlıdır: kurulum
     * sayfasında token kutusunu boş bırakabilirsin.
     *
     * This example is split into three parts (the tabs at the top of Arduino IDE):
     *   - WifiKurulum : Wi-Fi and token setup (SmartProv)
     *   - IotBaglanti : iot.pinoo.io connection, sending data, receiving commands
     *   - Proje       : The modules and what they do (change this for your own project)
     *
     * Connections:
     *   - Light sensor (LDR)  → Port 5  (goes to iot.pinoo.io as "isikSiddeti")
     *   - LED module          → Port 1  (turns on/off with the "ledKontrol" command on iot.pinoo.io)
     *
     * The board's USER LED shows the setup state: fast blinking = setup mode,
     * slow = connecting, steady = connected. To erase the saved Wi-Fi, hold the
     * BOOT button for 3 seconds while the board is connected.
     *
     * Required: Tools > Partition Scheme > "Huge APP (3MB No OTA/1MB SPIFFS)".
     *
     * EN: Set up Wi-Fi from your phone (SmartProv captive portal) and connect to iot.pinoo.io.
     *     No credentials in the code. Split into WifiKurulum / IotBaglanti / Proje tabs.
     */

    #include <Pinoo.h>
    #include "WifiKurulum.h"
    #include "IotBaglanti.h"
    #include "Proje.h"

    void setup() {
      Serial.begin(115200);
      projeBaslat();       // prepare the modules
      wifiKurulumBaslat(); // start the Wi-Fi setup (opens the "Pinoo_XXXX" network if needed)
    }

    void loop() {
      wifiKurulumGuncelle();  // setup page and Wi-Fi connection

      if (!wifiBagliMi()) {
        return;  // no Wi-Fi, so don't try to connect to iot.pinoo.io
      }

      if (iotBaglan(iotToken())) {  // (re)connect to iot.pinoo.io if needed
        iotGuncelle();              // handle incoming commands
        projeCalistir();            // measure and send
      }
    }
    ```

=== "WifiKurulum.h"

    ```cpp title="WifiKurulum.h"
    // Wi-Fi and token setup (SmartProv).
    #pragma once
    #include <Arduino.h>

    void   wifiKurulumBaslat();    // call once in setup()
    void   wifiKurulumGuncelle();  // call every time in loop()
    bool   wifiBagliMi();          // connected to Wi-Fi?
    String iotToken();             // iot.pinoo.io token: from the setup page or from activation
    ```

=== "WifiKurulum.cpp"

    ```cpp title="WifiKurulum.cpp"
    // Wi-Fi and token setup (SmartProv).
    //
    // If no Wi-Fi is saved, the board opens a network called "Pinoo_XXXX". When you connect to it from
    // your phone, the setup page opens (if it doesn't, 192.168.4.1 in the browser). Wi-Fi and token are
    // entered there and saved on the board.

    #define SP_AP_PREFIX "Pinoo"  // name of the setup network: Pinoo_XXXX
    #include <SmartProv.h>
    #include "WifiKurulum.h"
    #include <Preferences.h>

    // On Pinoo ESP32 the status LED is the USER LED (GPIO 13) and the reset button is BOOT (GPIO 0).
    // SmartProv's default LED pin (GPIO 2) is not used, because on this board it is connected to Motor 1.
    static const uint8_t DURUM_LED = 13;
    static const uint8_t SIFIRLAMA_DUGMESI = 0;

    static SmartProv kurulum;

    void wifiKurulumBaslat() {
      // Add a box for the iot.pinoo.io token to the setup page
      kurulum.addField("iot_token", "iot.pinoo.io device access token", "Paste the token here");
      kurulum.begin(SIFIRLAMA_DUGMESI, DURUM_LED);
      kurulum.onConnected([]() {
        Serial.print("Connected to Wi-Fi. IP: ");
        Serial.println(kurulum.getIP());
      });
    }

    void wifiKurulumGuncelle() {
      kurulum.update();
    }

    bool wifiBagliMi() {
      return kurulum.isConnected();
    }

    // Token önce kurulum sayfasından (SmartProv) okunur. Orada yoksa Pinoo Kontrol Merkezi ile
    // aktivasyonda karta yazılan kopyaya bakılır. Böylece BOOT ile kurulum sıfırlansa da token kaybolmaz.
    // Token from the setup page first; otherwise the copy written at activation by Pinoo Control Center.
    String iotToken() {
      String t = kurulum.getField("iot_token");
      if (t.length() > 0) return t;
      Preferences p;
      if (p.begin("pinoo", true)) {
        t = p.getString("iot_token", "");
        p.end();
      }
      return t;
    }
    ```

=== "IotBaglanti.h"

    ```cpp title="IotBaglanti.h"
    // Connection to iot.pinoo.io (ThingsBoard).
    #pragma once
    #include <Arduino.h>

    bool iotBaglan(const String& token);           // connects if not connected; returns true if connected
    void iotGuncelle();                            // call in loop(): handles incoming commands
    void iotGonder(const char* ad, float deger);   // sends a value to iot.pinoo.io
    ```

=== "IotBaglanti.cpp"

    ```cpp title="IotBaglanti.cpp"
    // Connection to iot.pinoo.io (ThingsBoard).

    #include <WiFi.h>
    #include <Arduino_MQTT_Client.h>
    #include <ThingsBoard.h>
    #include "IotBaglanti.h"
    #include "Proje.h"

    static const char* SUNUCU = "iot.pinoo.io";
    static const uint16_t PORT = 1883;

    static WiFiClient wifiIstemcisi;
    static Arduino_MQTT_Client mqttIstemcisi(wifiIstemcisi);
    static ThingsBoard tb(mqttIstemcisi);

    static unsigned long sonDeneme = 0;

    // Commands from the dashboard on iot.pinoo.io. The command names are defined in Proje.h.
    static RPC_Response ledKomutu(const RPC_Data& veri) {
      bool ac = veri.as<bool>();
      ledKomutuGeldi(ac);  // what to do is in Proje.cpp
      return RPC_Response("ledStatus", ac);
    }

    static const std::array<RPC_Callback, 1U> komutlar = {
      RPC_Callback{ "ledKontrol", ledKomutu }
    };

    bool iotBaglan(const String& token) {
      if (tb.connected()) {
        return true;
      }
      if (token.length() == 0) {
        return false;  // no token was entered on the setup page
      }
      if (millis() - sonDeneme < 3000) {
        return false;  // wait a little after a failed attempt
      }
      sonDeneme = millis();

      Serial.println("Connecting to iot.pinoo.io...");
      if (!tb.connect(SUNUCU, token.c_str(), PORT)) {
        Serial.println("Could not connect. Check the token (hold BOOT for 3 s to redo the setup).");
        return false;
      }
      tb.RPC_Subscribe(komutlar.cbegin(), komutlar.cend());
      Serial.println("Connected to iot.pinoo.io!");
      return true;
    }

    void iotGuncelle() {
      tb.loop();
    }

    void iotGonder(const char* ad, float deger) {
      tb.sendTelemetryData(ad, deger);
    }
    ```

=== "Proje.h"

    ```cpp title="Proje.h"
    // The project itself: modules and what they do.
    #pragma once
    #include <Arduino.h>

    void projeBaslat();               // in setup(): prepare the modules
    void projeCalistir();             // in loop(): measure and send
    void ledKomutuGeldi(bool ac);     // called when the "ledKontrol" command arrives from iot.pinoo.io
    ```

=== "Proje.cpp"

    ```cpp title="Proje.cpp"
    // The project itself: modules and what they do.
    // For your own project, you only need to change this file.

    #include <Pinoo.h>
    #include "Proje.h"
    #include "IotBaglanti.h"

    Pinoo_Ldr isikSensoru(DOOR5);  // Light sensor on Port 5 (with Wi-Fi on, use DOOR5, 8 or 9)
    Pinoo_Led led(DOOR1);          // LED on Port 1

    static unsigned long sonGonderim = 0;

    void projeBaslat() {
      isikSensoru.begin();
      led.begin();
    }

    void projeCalistir() {
      // Send the light level every 2 seconds
      if (millis() - sonGonderim < 2000) {
        return;
      }
      sonGonderim = millis();

      int isikSiddeti = isikSensoru.getLightPercentage();  // 0-100
      iotGonder("isikSiddeti", isikSiddeti);
      Serial.print("Light level: %");
      Serial.println(isikSiddeti);
    }

    void ledKomutuGeldi(bool ac) {
      if (ac) led.turnOn(); else led.turnOff();
      Serial.println(ac ? "LED on" : "LED off");
    }
    ```

***

### 4. Upload the Code to the Board

Plug the board into the computer, choose the right port and press the **Upload** button. When the upload is done, open the **Serial Monitor** at **115200** baud to see what the board is doing.

***

### 5. Connecting the Board to Wi-Fi (Provisioning Time!)

Now we'll **introduce the board to the internet for the first time.**

1. When the board starts, it can't find a saved Wi-Fi and goes into **setup mode**. The board's **USER LED** blinks quickly.
2. Look at the Wi-Fi list on your phone. You'll see a network that starts with **"Pinoo_"** (for example `Pinoo_3A7F`). Connect to this network.
3. The setup page opens on your phone by itself. If it doesn't, go to **192.168.4.1** in the browser.
4. Choose your home or school Wi-Fi network from the list and type its password.
5. In the **iot.pinoo.io device access token** box, paste the access token you copied in step 1.
6. Save. The board connects to Wi-Fi; the USER LED first blinks slowly, then stays on once connected.

From now on the board remembers this information every time it starts and connects by itself. When you see `Connected to iot.pinoo.io!` in the Serial Monitor, you'll start seeing the light level on your dashboard on iot.pinoo.io.

!!! tip "Changing the Wi-Fi or the token"
    While the board is connected to Wi-Fi, hold the **BOOT** button for **3 seconds**. The saved information is erased and the board goes back into setup mode.

***

### Why Provisioning Matters in Real Life

Provisioning means the device:

* **Knows who it belongs to**,
* **Learns which network to connect to**,
* And **learns to send data to the right platform**.

Just like when a new employee starts a job:

* They get an ID card,
* They connect to the office network,
* They're given a job description.

**The device also becomes "accepted" on the internet.**

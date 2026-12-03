---
icon: material/cloud-sync
---

# How to Use Pinoo Moto with iot.pinoo.io

With its strong motor drivers, many RJ11 ports and built-in parts, Pinoo Moto is at the center of robotics projects. When we bring this board together with **iot.pinoo.io** (an IoT platform based on ThingsBoard), we can watch and control our robot and sensors over the internet from anywhere in the world.

To give Pinoo Moto wireless internet, an external **ESP-01 (ESP8266 Wi-Fi)** module is plugged into a special socket on the board.

In this new setup:

* **ESP-01 (Transparent Bridge):** No Wi-Fi name, password or server token is written into the code. Thanks to the **SmartProv** library, the module opens a Wi-Fi access point (Captive Portal) the first time it starts. You connect with your phone and save your home/school Wi-Fi details and your `iot.pinoo.io` token from a web page. The ESP-01 only does a **"Take - Pass - Send"** job: it sends the data coming from Pinoo Moto straight to the cloud, and passes the remote control (RPC) commands coming from the cloud straight to Pinoo Moto.
* **Pinoo Moto (Brain & Logic):** All sensor reading, motor driving, actuator control and RPC function definitions happen on the Pinoo Moto side.

***

## 1. How It Works and Architecture

The **ATmega328P** microcontroller at the heart of Pinoo Moto and the **ESP-01** Wi-Fi chip work together in perfect harmony:

```mermaid
flowchart LR
    Sensors["Pinoo Sensors / Motors"] <--> PinooMoto["Pinoo Moto (ATmega328P)\nReads Sensors / Drives Motors / Handles RPC"]
    PinooMoto <-->|"Serial Port (UART)\n9600 Baud (D0/D1)"| ESP01["ESP-01 (SmartProv)\nTransparent Wi-Fi & MQTT Bridge"]
    ESP01 <-->|"Wi-Fi (MQTT 1883)"| Cloud["iot.pinoo.io\n(ThingsBoard Cloud)"]
```

* **Telemetry (Upstream):** Pinoo Moto writes a line such as `{"light":80}` or `{"temp":24}` to the serial port. The ESP-01 catches it and publishes it to the `v1/devices/me/telemetry` MQTT topic.
* **RPC Control (Downstream):** When a button is pressed on the ThingsBoard dashboard, the server sends `{"method":"setMotor","params":180}`. The ESP-01 catches this packet and sends it to Pinoo Moto over the serial port as the line `RPC:1:{"method":"setMotor","params":180}`. Pinoo Moto runs it and drives the motor.

***

## 2. Hardware and Pins

The ESP-01 module has 8 pins. The Pinoo Moto board has a 2x4 female header socket designed especially for this module.

| ESP-01 Pin      | Function                                | On Pinoo Moto                          |
| --------------- | --------------------------------------- | -------------------------------------- |
| **VCC**         | 3.3V Power Input                        | Output of the 3.3V regulator on the board |
| **GND**         | Ground (0V)                             | System Ground (GND)                    |
| **TX**          | Serial Data Out (Transmit)              | Pinoo Moto D0 (RX)                     |
| **RX**          | Serial Data In (Receive)                | Pinoo Moto D1 (TX)                     |
| **CH\_PD (EN)** | Chip Enable                             | 3.3V (pulled High internally)          |
| **RST**         | Reset Pin                               | Normally unconnected                   |
| **GPIO0**       | Run / Flash Mode (Factory Reset)        | High / Floating in normal use          |
| **GPIO2**       | Status LED                              | Status indicator                       |

!!! warning "Warning"

    **3.3V VOLTAGE WARNING:** The ESP-01 module works only with 3.3V. If it is powered with 5V, it can be permanently damaged. The built-in socket on the Pinoo Moto board takes care of this voltage conversion automatically.

***

## 3. How to Program the ESP-01 Module

The ESP-01 module has no USB socket of its own. So, to upload the firmware to it, you use a USB programmer:

### Method 1: With an ESP-01 USB Programming Adapter (Recommended)

ESP-01 USB adapters with a CH340 chip are easy to find and are the most practical solution:

1. **If it has a Programming Mode switch:** Move the tiny slide switch on it to `PROG` mode, plug in the ESP-01 and connect it to your computer's USB port.
2. **If there is no switch:** Temporarily connect the ESP-01's `GPIO0` pin to its `GND` pin with a jumper or a button. As soon as you plug it into USB, the module will start in programming mode.

### Method 2: With a USB-TTL (FTDI / CP2102) Converter

* **USB-TTL 3.3V** -> ESP-01 VCC and CH\_PD (EN)
* **USB-TTL GND** -> ESP-01 GND and GPIO0 (must be connected to GND while uploading)
* **USB-TTL RX** -> ESP-01 TX
* **USB-TTL TX** -> ESP-01 RX

***

## 4. Arduino IDE Setup

You don't need to install the **PubSubClient** and **SmartProv** libraries for the ESP-01 separately (or add them as ZIP files): both come with the **Pinoo ESP8266 Boards** package. For this, two packages are installed: the ESP8266 core and Pinoo ESP8266 Boards. The Pinoo package uses the core from the ESP8266 package.

<div class="pinoo-steps" markdown>

### Add the board manager URLs

In the **File > Preferences** menu, add these two URLs (each on its own line) to the **Additional boards manager URLs** field. If you already added one for Pinoo AVR / ESP32, only add the missing one:

```
https://arduino.esp8266.com/stable/package_esp8266com_index.json
https://raw.githubusercontent.com/mobilitysoftware/pinoo_boards_arduino/main/package_pinoo_index.json
```

### Install the ESP8266 core

In the **Tools > Board > Boards Manager...** menu, search for `esp8266` and install the **esp8266 by ESP8266 Community** package. The Pinoo ESP-01 board has been tested with version **3.1.2**.

### Install the Pinoo ESP8266 Boards package

In the same Boards Manager, search for `Pinoo ESP8266 Boards` and click **Install**. The SmartProv and PubSubClient libraries come ready in this package.

### Select the board

Select **Tools > Board > Pinoo ESP8266 Boards > Pinoo ESP-01 (ESP8266)**. The flash size (1MB, FS 64KB) and upload speed (115200) are already set in this board definition. You only need to choose the ESP-01 adapter's COM port as the **Port**.

</div>

!!! info "Info"

    If you used to work with "Generic ESP8266 Module" and a hand-installed SmartProv, it's a good idea to remove SmartProv and PubSubClient from your own libraries folder and switch to the Pinoo package. Two different versions can cause compile conflicts.

***

## 5. ESP-01 SmartProv Firmware Code (Transparent Bridge)

The code is exactly the same as the `examples/Pinoo_Moto/ThingsBoard_ESP01/ESP01_ThingsBoard_Firmware` example in the SDK. You can also open it in the Arduino IDE from **File > Examples > Pinoo > Pinoo\_Moto > ThingsBoard\_ESP01**.

Upload the program below to your ESP-01 module. **You don't need to write any Wi-Fi password or token in the code!**

```cpp
/**
 * @file ESP01_ThingsBoard_Firmware.ino
 * @brief Smart-Provisioned (SmartProv) Transparent IoT Bridge for Pinoo Moto
 * 
 * This program is uploaded to the ESP-01 (ESP8266) module.
 * 
 * FEATURES:
 * 1. SmartProv Captive Portal:
 *    - On first start, or when it can't connect to a network, it opens a Wi-Fi access point (AP) named "Pinoo_Moto_IoT_XXXX".
 *    - The user connects with a phone/computer and enters the Wi-Fi network, its password and the ThingsBoard Token / Server details.
 *    - No Wi-Fi or API details are hardcoded in the code!
 * 
 * 2. Transparent "Take - Pass - Send" Communication Line:
 *    - The ESP-01 holds no sensor or motor logic.
 *    - It publishes the telemetry lines (in JSON format) coming from Pinoo Moto over the serial port straight to ThingsBoard.
 *    - It passes the remote control (RPC) commands from ThingsBoard straight to Pinoo Moto over the serial port.
 *    - When the "SYS:RESET_WIFI" command comes from Pinoo Moto, it erases the saved network details and goes back to setup mode.
 *    - Kart Pinoo Kontrol Merkezi ile aktive edildiyse Pinoo Moto token'ı "SYS:TOKEN:<token>" ile verir.
 *      Bu durumda kurulum sayfasında token kutusu boş bırakılabilir. Aktivasyon token'ı varsa
 *      kurulum sayfasındaki token'dan önce gelir (eski bir token sayfada kalmış olabilir).

 * 
 * Hardware:
 *   - ESP-01 (ESP8266, 1MB Flash)
 *   - Serial Port: 9600 Baud (matches Pinoo Moto)
 * 
 * Libraries (all come with the "Pinoo ESP8266 Boards" package, no separate install):
 *   - SmartProv (v2.1.3+)
 *   - PubSubClient (TBPubSubClient)
 * Arduino IDE board: Tools > Board > Pinoo ESP8266 Boards > Pinoo ESP-01 (ESP8266)
 * 
 * @author Pinoo Robotics
 */

#define SP_AP_PREFIX        "Pinoo_Moto_IoT" // Setup AP name: Pinoo_Moto_IoT_XXXX
#define SP_RESET_PIN        0                // GPIO0 (Factory reset button)
#define SP_LED_PIN          2                // GPIO2 (Status LED)
#define SP_RESET_HOLD_MS    3000             // How long to hold for a reset

#define MQTT_MAX_PACKET_SIZE 512             // MQTT packet size large enough for ThingsBoard

#include <ESP8266WiFi.h>
#include <PubSubClient.h>
#include <SmartProv.h>

// =============================================================================
// OBJECTS AND DEFINITIONS
// =============================================================================
SmartProv prov;
WiFiClient espClient;
PubSubClient mqttClient(espClient);

#define SERIAL_BAUD 9600

// ThingsBoard Configuration Parameters
String tbServer = "iot.pinoo.io";
int    tbPort   = 1883;
String tbToken  = "";
bool   tokenFromBoard  = false;  // Pinoo Moto aktivasyon token'ı verdi mi? (verdiyse o kullanılır)

unsigned long lastMqttRetry = 0;
bool tbConnectedLast = false;

// =============================================================================
// THINGSBOARD RPC (REMOTE CONTROL) CALLBACK
// =============================================================================
// Passes the RPC commands from ThingsBoard to Pinoo Moto as they are (Transparent Bridge).
void onMqttMessage(char* topic, byte* payload, unsigned int length) {
  String message = "";
  for (unsigned int i = 0; i < length; i++) {
    message += (char)payload[i];
  }

  // Topic format: v1/devices/me/rpc/request/{requestId}
  String topicStr = String(topic);
  String requestId = "";
  int lastSlash = topicStr.lastIndexOf('/');
  if (lastSlash != -1) {
    requestId = topicStr.substring(lastSlash + 1);
  }

  // Format passed to Pinoo Moto:
  // RPC:<requestId>:<payload_json>
  // E.g.: RPC:1:{"method":"setMotor","params":180}
  Serial.print("RPC:");
  Serial.print(requestId);
  Serial.print(":");
  Serial.println(message);
}

// =============================================================================
// THINGSBOARD MQTT CONNECTION
// =============================================================================
boolean connectThingsBoard() {
  if (tbToken.length() == 0) {
    Serial.println("[ERROR:TB_TOKEN_EMPTY]");
    return false;
  }

  Serial.println("[STATUS:TB_CONNECTING]");
  // In ThingsBoard MQTT, the username is the Device Token and the password is empty.
  if (mqttClient.connect("PinooMoto_Bridge", tbToken.c_str(), NULL)) {
    Serial.println("[STATUS:TB_CONNECTED]");
    // Listen for RPC commands
    mqttClient.subscribe("v1/devices/me/rpc/request/+");
    tbConnectedLast = true;
    return true;
  } else {
    Serial.print("[ERROR:TB_CONNECT_FAILED:");
    Serial.print(mqttClient.state());
    Serial.println("]");
    tbConnectedLast = false;
    return false;
  }
}

// =============================================================================
// SETUP
// =============================================================================
void setup() {
  Serial.begin(SERIAL_BAUD);
  delay(100);

  Serial.println("\n[PINOO_MOTO_ESP01_SMARTPROV_START]");

  // Add custom form fields to the SmartProv setup page
  // These fields are shown to the user on the captive portal page:
  prov.addField("tb_token",  "ThingsBoard Device Token (Access Token)", "Paste your token");
  prov.addField("tb_server", "ThingsBoard Server Address",              "iot.pinoo.io");
  prov.addField("tb_port",   "ThingsBoard Port (Default: 1883)",      "1883");

  // Start SmartProv
  prov.begin(SP_RESET_PIN, SP_LED_PIN);

  // Callback that runs when Wi-Fi connects
  prov.onConnected([]() {
    Serial.println("[STATUS:WIFI_CONNECTED]");
    Serial.print("[INFO:IP:");
    Serial.print(prov.getIP());
    Serial.println("]");

    // Read the saved ThingsBoard parameters from flash
    String savedServer = prov.getField("tb_server");
    String savedPort   = prov.getField("tb_port");
    String savedToken  = prov.getField("tb_token");

    if (savedServer.length() > 0) tbServer = savedServer;
    if (savedPort.length() > 0)   tbPort   = savedPort.toInt();
    if (savedToken.length() > 0 && !tokenFromBoard) tbToken = savedToken;

    Serial.print("[INFO:TB_SERVER:");
    Serial.print(tbServer);
    Serial.println("]");

    mqttClient.setServer(tbServer.c_str(), tbPort);
    mqttClient.setCallback(onMqttMessage);

    connectThingsBoard();
  });
}

// =============================================================================
// LOOP
// =============================================================================
void loop() {
  // 1. Update the SmartProv state machine (Captive Portal / Wi-Fi connection)
  prov.update();

  // If in setup mode (AP open)
  if (prov.isSetupMode()) {
    // We can tell Pinoo Moto from time to time that we are in setup mode
    static unsigned long lastSetupNotify = 0;
    if (millis() - lastSetupNotify > 5000) {
      lastSetupNotify = millis();
      Serial.println("[STATUS:SETUP_MODE]");
    }
  }

  // 2. Wi-Fi and MQTT Management
  if (prov.isConnected()) {
    if (!mqttClient.connected()) {
      if (tbConnectedLast) {
        Serial.println("[STATUS:TB_DISCONNECTED]");
        tbConnectedLast = false;
      }

      unsigned long now = millis();
      if (now - lastMqttRetry > 5000) {
        lastMqttRetry = now;
        connectThingsBoard();
      }
    } else {
      mqttClient.loop();
    }
  }

  // 3. TRANSPARENT BRIDGE: Read the data coming from Pinoo Moto over the serial port
  if (Serial.available()) {
    String line = Serial.readStringUntil('\n');
    line.trim();

    if (line.length() > 0) {
      // TELEMETRY SENDING:
      // If Pinoo Moto sent a plain JSON line {"temp":25,...} or TELEMETRY:{...}
      if (line.startsWith("{") && line.endsWith("}")) {
        if (mqttClient.connected()) {
          mqttClient.publish("v1/devices/me/telemetry", line.c_str());
          Serial.println("[STATUS:TELEMETRY_SENT]");
        } else {
          Serial.println("[ERROR:TB_NOT_CONNECTED]");
        }
      }
      else if (line.startsWith("TELEMETRY:") || line.startsWith("telemetry:")) {
        String payload = line.substring(line.indexOf(':') + 1);
        payload.trim();
        if (mqttClient.connected()) {
          mqttClient.publish("v1/devices/me/telemetry", payload.c_str());
          Serial.println("[STATUS:TELEMETRY_SENT]");
        } else {
          Serial.println("[ERROR:TB_NOT_CONNECTED]");
        }
      }
      // ATTRIBUTE SENDING:
      // If Pinoo Moto wants to send board attributes (e.g.: ATTR:{"firmware":"1.0"})
      else if (line.startsWith("ATTR:") || line.startsWith("attr:")) {
        String payload = line.substring(line.indexOf(':') + 1);
        payload.trim();
        if (mqttClient.connected()) {
          mqttClient.publish("v1/devices/me/attributes", payload.c_str());
          Serial.println("[STATUS:ATTR_SENT]");
        }
      }
      // RPC RESPONSE:
      // If an RPC result needs to be sent back to ThingsBoard (e.g.: RPC_RESP:1:{"status":"ok"})
      else if (line.startsWith("RPC_RESP:")) {
        int firstColon = line.indexOf(':');
        int secondColon = line.indexOf(':', firstColon + 1);
        if (secondColon != -1) {
          String reqId = line.substring(firstColon + 1, secondColon);
          String respPayload = line.substring(secondColon + 1);
          String topic = "v1/devices/me/rpc/response/" + reqId;
          if (mqttClient.connected()) {
            mqttClient.publish(topic.c_str(), respPayload.c_str());
          }
        }
      }
      // AKTİVASYON TOKEN'I:
      // Pinoo Moto, Pinoo Kontrol Merkezi aktivasyonunda kaydedilen token'ı gönderir
      // (SYS:TOKEN:<token>). Kurulum sayfasındaki token'dan önce gelir.
      // Token is kept in RAM only; Pinoo Moto sends it again after every restart.
      else if (line.startsWith("SYS:TOKEN:")) {
        String t = line.substring(10);
        t.trim();
        if (t.length() > 0 && t.length() < 64 && t != tbToken) {
          tbToken = t;
          tokenFromBoard = true;
          Serial.println("[STATUS:TOKEN_FROM_BOARD]");
          if (mqttClient.connected()) mqttClient.disconnect();
          lastMqttRetry = 0;  // hemen yeniden bağlan / reconnect right away
        }
      }
      // SYSTEM / SETTINGS RESET COMMAND:
      // If Wi-Fi/Token should be reset with a button on Pinoo Moto
      else if (line == "SYS:RESET_WIFI" || line == "RESET_WIFI") {
        Serial.println("[ACTION:RESETTING_CREDENTIALS]");
        prov.resetCredentials();
      }
      // STATUS QUERY
      else if (line == "SYS:STATUS?" || line == "STATUS?") {
        Serial.print("[STATUS:WIFI=");
        Serial.print(prov.isConnected() ? "CONNECTED" : (prov.isSetupMode() ? "SETUP_MODE" : "DISCONNECTED"));
        Serial.print(",TB=");
        Serial.print(mqttClient.connected() ? "CONNECTED" : "DISCONNECTED");
        Serial.println("]");
      }
    }
  }
}
```

***

## 6. How to Do the First Setup (Provisioning) with SmartProv

After the firmware is uploaded, when the device runs for the first time it can't find a saved network, so it goes into setup mode:

1. Open the Wi-Fi settings on your phone or computer.
2. Connect to the **`Pinoo_Moto_IoT_XXXX`** network in the list.
3. As soon as you connect, the **SmartProv Setup Page** opens automatically in your browser (if it doesn't, go to `192.168.4.1` in your browser).
4. **Wi-Fi Selection:** Nearby networks are scanned; choose your home or school network and enter its password.
5. **ThingsBoard Details:**
   * **ThingsBoard Device Token:** If you [activated your board with Pinoo Control Center](activation.md), **leave it empty**: the token is stored on Pinoo Moto and handed to the ESP-01 automatically. Otherwise paste the device access token you got from [iot.pinoo.io](https://iot.pinoo.io).
   * **ThingsBoard Server Address:** You can leave it as the default `iot.pinoo.io`.
   * **ThingsBoard Port:** You can leave it as the standard `1883`.
6. Press the **Save** button.
7. The module writes the details to its permanent memory, restarts and connects straight to your Wi-Fi network and the ThingsBoard server!

!!! warning "Warning"

    In setup mode, the RGB LED on Pinoo Moto lights up **orange**. When you move the device to a new network or change the token, you need to enter this mode again.

!!! success "Success"

    **If you want to change the settings again:**

    * hold the GPIO0 pin on the ESP-01 to GND for 3 seconds,
    * send the `SYS:RESET_WIFI` command over the serial port,
    * or run the `resetWifi` command from the ThingsBoard dashboard.

    The module clears its memory and opens AP setup mode again.

***

## 7. VERY IMPORTANT: The Rule for Uploading Code to Pinoo Moto

!!! danger "Important"

    **SERIAL PORT CONFLICT RULE:** The microcontroller of the Pinoo Moto board (ATmega328P) shares **the same D0 (RX) and D1 (TX) pins** with its Type-C USB port and the ESP-01 socket.

    * **While uploading code to Pinoo Moto from your computer with the USB cable, TEMPORARILY REMOVE the ESP-01 module from its socket.**
    * After the upload is finished, you can plug the ESP-01 back into its socket, even if the USB cable stays connected.
    * Otherwise your computer can't connect to the board and you'll get the `avrdude: stk500_recv(): programmer is not responding` error!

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

### 3. Downloading the Required Library and Setting Up Arduino IDE

#### Library: WiFiManager

[https://drive.google.com/file/d/1xC-OsbrNNksAdynaH2v_eg3mHDbrV-sh/view?usp=sharing](https://drive.google.com/file/d/1xC-OsbrNNksAdynaH2v_eg3mHDbrV-sh/view?usp=sharing)

> WiFiManager lets you **easily set up the board's Wi-Fi with your phone**.

1. Download the **WiFiManager-2.0.1.7.zip** file from the link above.
2. Open Arduino IDE.
3. From the menu, choose **Sketch → Include Library → Add .ZIP Library**.
4. Select the .zip file you downloaded and add it.

Now Arduino IDE can use the WiFiManager library.

## Installing the ESP32 Board Library

```
https://espressif.github.io/arduino-esp32/package_esp32_index.json
```

***

```cpp
#include <WiFi.h>
#include <WiFiManager.h>
#include <EEPROM.h>
#include <Arduino_MQTT_Client.h>
#include <ThingsBoard.h>

// Wi-Fi and ThingsBoard settings
constexpr char TOKEN[] = "token";
constexpr char THINGSBOARD_SERVER[] = "iot.pinoo.io";
constexpr uint16_t THINGSBOARD_PORT = 1883U;
constexpr uint32_t MAX_MESSAGE_SIZE = 1024U;
constexpr uint32_t SERIAL_DEBUG_BAUD = 115200U;

// Hardware pins
#define ROLE_PIN 16
#define MOTION_PIN 17
#define LDR_PIN 36

int ldrValue = 0;
int ldrPercentage = 0;

// Connection objects
WiFiClient wifiClient;
Arduino_MQTT_Client mqttClient(wifiClient);
ThingsBoardSized<32> tb(mqttClient, MAX_MESSAGE_SIZE);

// Function prototypes
void setupWiFi();
bool reconnect();
RPC_Response roleKontrol(const RPC_Data &data);
void sendMotionToThingsBoard(bool hareketVar);
void isikSiddetiKontrol();
void sendDataToThingsBoard(float isikSiddeti);

// RPC definitions
const std::array<RPC_Callback, 12U> callbacks = {
  RPC_Callback{ "roleKontrol", roleKontrol }
};

// Motion tracking
bool previousMotionState = false;

void setup() {
  Serial.begin(SERIAL_DEBUG_BAUD);
  pinMode(ROLE_PIN, OUTPUT);
  pinMode(MOTION_PIN, INPUT);

  setupWiFi();

  analogReadResolution(10);

  // ThingsBoard MQTT connection (with retries)
  int retry = 0;
  while (!tb.connect(THINGSBOARD_SERVER, TOKEN, THINGSBOARD_PORT) && retry < 5) {
    Serial.println("Could not connect to ThingsBoard. Trying again...");
    delay(2000);
    retry++;
  }
  if (retry == 5) {
    Serial.println("Connection failed. Restarting the ESP...");
    delay(2000);
    ESP.restart();
  }

  // RPC subscription
  if (!tb.RPC_Subscribe(callbacks.cbegin(), callbacks.cend())) {
    Serial.println("RPC subscription failed. Restarting the ESP...");
    delay(2000);
    ESP.restart();
  }

  Serial.println("System ready.");
}

void loop() {
  if (!reconnect()) {
    return;
  }

  // Motion check
  bool currentMotionState = digitalRead(MOTION_PIN);
  if (currentMotionState != previousMotionState) {
    previousMotionState = currentMotionState;
    sendMotionToThingsBoard(currentMotionState);
  }

  isikSiddetiKontrol();
  sendDataToThingsBoard(ldrValue);

  tb.loop();
  delay(100);
}

void setupWiFi() {
  Serial.println("Starting Wi-Fi pairing...");
  WiFiManager wifiManager;
  wifiManager.setTimeout(180); // 3 minutes

  // Keep this commented out except for the first setup
  // wifiManager.resetSettings();

  if (!wifiManager.autoConnect("Pinoo-ESP32")) {
    Serial.println("Wi-Fi connection failed! Restarting the ESP...");
    delay(3000);
    ESP.restart();
  }

  Serial.println("Wi-Fi connection successful.");
  Serial.print("IP address: ");
  Serial.println(WiFi.localIP());
}

bool reconnect() {
  if (WiFi.status() != WL_CONNECTED) {
    setupWiFi();
  }
  return WiFi.status() == WL_CONNECTED;
}

void isikSiddetiKontrol() {
  ldrValue = analogRead(LDR_PIN);
  ldrPercentage = map(ldrValue, 0, 1023, 0, 100);
  Serial.print("Light Level: ");
  Serial.println(ldrValue);
}

void sendDataToThingsBoard(float isikSiddeti) {
  String jsonData = "{\"isikSiddeti\":" + String(isikSiddeti) + "}";
  tb.sendTelemetryJson(jsonData.c_str());
  Serial.println("Light data sent");
}

void sendMotionToThingsBoard(bool hareketVar) {
  String jsonData = "{\"hareketVar\":";
  jsonData += hareketVar ? "true" : "false";
  jsonData += "}";
  tb.sendTelemetryJson(jsonData.c_str());
  Serial.print("Movement state sent: ");
  Serial.println(hareketVar ? "Yes" : "No");
}

RPC_Response roleKontrol(const RPC_Data &data) {
  int dataInt = data;
  digitalWrite(ROLE_PIN, dataInt == 1 ? HIGH : LOW);
  return RPC_Response("status", dataInt);
}

```

### 4. Paste the Example Code into Arduino

1. Take the example Arduino code above.
2. Paste it into Arduino IDE.
3. Find this line in the code:

```cpp
constexpr char TOKEN[] = "token"; // ThingsBoard access token
```

4. Replace the part that says `"token"` with the access token you copied from the device screen on iot.pinoo.io.

The board is now ready to talk to iot.pinoo.io!

***

### 5. Plug the Board into the Computer and Upload the Code

* Choose the right port in Arduino IDE
* Press the Upload button
* Once the code is uploaded successfully, the board will go into waiting mode

***

### 6. Connecting the Device to Wi-Fi (Provisioning Time!)

Now we'll **introduce the device to the internet for the first time.**

#### Steps:

1. When the device starts, the text **"Configure WiFi"** will appear in the Serial Monitor.
2. Look at the Wi-Fi list on your phone.<br>
   ➤ You'll see a network that starts with **“Pinoo...”**.
3. Connect to this network.
4. A page will open automatically in your phone's browser.<br>
   (If it doesn't open, go to 192.168.4.1.)
![](../assets/screenshot-2025-07-03-14-59-33-026-com-google-android-captiveportallogin.jpg){ width="188" loading=lazy }
Press the Configure WiFi button. Pinoo will search for Wi-Fi networks. Choose your own network, enter your password and press the Connect button.
![](../assets/screenshot-2025-07-03-14-59-55-920-com-google-android-captiveportallogin.jpg){ width="188" loading=lazy }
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

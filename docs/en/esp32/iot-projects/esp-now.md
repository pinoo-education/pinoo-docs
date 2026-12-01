---
icon: material/access-point
---

# What Is ESP Now?

## Wireless LED Control Between ESP32 Devices with ESP-NOW

### What Is ESP-NOW?

**ESP-NOW** is a wireless communication protocol developed by Espressif and used especially on ESP8266 and ESP32 devices. It uses little power and communicates quickly. Unlike regular Wi-Fi connections, it lets devices talk to each other directly, without needing an internet connection.

#### Main Features:

* **Low power use:** Ideal for battery-powered systems.
* **Support for many devices:** One device can send data to / receive data from several devices at the same time.
* **Low delay:** Gives a quick response in real-time applications.
* **Secure data transfer:** Communicates securely thanks to encryption support.
* **No Wi-Fi network needed:** Devices can talk without an SSID or password.

***

### Project: Controlling an LED with a Button

In this project, we'll use two **Pinoo ESP32** boards. The goal is that when you press the button on one board, the LED on the other board turns on.

#### Materials Needed:

* 2x Pinoo ESP32
* 1x Button
* 1x LED
* Connection cables

***

### Hardware Connections

#### Sender Board (Button):

* **GPIO16 (port 1)**
*

![](../assets/sema-2.png){ width="375" loading=lazy }

***

#### Receiver Board (LED):

* **GPIO16 (port 1)**
*

![](../assets/sema-1.png){ width="375" loading=lazy }

***

### Step 1: The Receiver Board's Code

First, upload the code below to the receiver board and copy the board's MAC address (for example `C8:F0:9E:9E:0B:D0`) from the **Serial Monitor**.

```cpp
#include <esp_now.h>
#include <WiFi.h>

#define LED_PIN 16

typedef struct {
  bool buttonPressed;
} struct_message;

struct_message incomingData;

void onDataRecv(const esp_now_recv_info_t *recv_info, const uint8_t *data, int len) {
  if (len == sizeof(incomingData)) {
    memcpy(&incomingData, data, len);
    Serial.print("Button state: ");
    Serial.println(incomingData.buttonPressed ? "PRESSED" : "NOT PRESSED");

    digitalWrite(LED_PIN, incomingData.buttonPressed ? HIGH : LOW);
  }
}

void setup() {
  Serial.begin(115200);
  pinMode(LED_PIN, OUTPUT);
  digitalWrite(LED_PIN, LOW);

  WiFi.mode(WIFI_STA);
  WiFi.disconnect();

  if (esp_now_init() != ESP_OK) {
    Serial.println("Could not start ESP-NOW");
    return;
  }

  Serial.print("Your MAC address: ");
  Serial.println(WiFi.macAddress()); // The address to add to the sender code

  esp_now_register_recv_cb(onDataRecv);
}

void loop() {
  // Listening all the time
}
```

***

### Step 2: The Sender Board's Code

In the code below, write the **receiver board's MAC address** that you just copied into this line, to match your own board:

```cpp
uint8_t receiverMac[] = {0xC8, 0xF0, 0x9E, 0x9E, 0x0B, 0xD0}; // Your own receiver MAC address
```

#### The Sender Board's Code:

```cpp
#include <esp_now.h>
#include <WiFi.h>

#define BUTTON_PIN 16

// Write the MAC address of the receiver ESP32 here
uint8_t receiverMac[] = {0xC8, 0xF0, 0x9E, 0x9E, 0x0B, 0xD0};

bool lastButtonState = HIGH;

typedef struct {
  bool buttonPressed;
} struct_message;

struct_message myData;

void setup() {
  Serial.begin(115200);
  pinMode(BUTTON_PIN, INPUT_PULLUP);  // Built-in pull-up enabled

  WiFi.mode(WIFI_STA);
  WiFi.disconnect();

  if (esp_now_init() != ESP_OK) {
    Serial.println("Could not start ESP-NOW");
    return;
  }

  esp_now_peer_info_t peerInfo = {};
  memcpy(peerInfo.peer_addr, receiverMac, 6);
  peerInfo.channel = 0;
  peerInfo.encrypt = false;

  if (esp_now_add_peer(&peerInfo) != ESP_OK) {
    Serial.println("Could not add peer");
    return;
  }

  Serial.println("Sender ready!");
}

void loop() {
  bool buttonState = digitalRead(BUTTON_PIN);

  if (buttonState != lastButtonState) {
    lastButtonState = buttonState;

    myData.buttonPressed = (buttonState == LOW); // true if the button is pressed

    esp_err_t result = esp_now_send(receiverMac, (uint8_t *)&myData, sizeof(myData));
    Serial.println(result == ESP_OK ? "Message sent" : "Send error!");

    delay(200); // Button bouncing time
  }
}
```

***

### Result

After you upload the codes above to both boards and make the circuit connections:

* **When you press the button on the sender board**,
* **The LED on the receiver board will turn on**,
* **When you release the button, the LED will turn off**.

---
icon: material/bluetooth
---

# What Is Bluetooth & How Do You Use It?

The Pinoo Moto has a built-in Bluetooth module (**JDY-23**, BLE). With the **Pinoo Control Center** app on your phone, you can connect to your board wirelessly and drive your car, or send and receive data with your own code. You don't need any extra cable or module.

![The Bluetooth module highlighted in the Pinoo module chart](../assets/moto-modul-bluetooth-modulu.jpg)

***

## 1. Hardware and Pins

This component is wired directly into the hardware of the Pinoo Moto board. That's why you don't need an external RJ11 connection.

| Feature                     | Description / Location   |
| --------------------------- | ------------------------ |
| **Pinoo Moto Connection**   | Built-in (On the Board)  |
| **Module**                  | JDY-23 (BLE)             |
| **Pin**                     | D0 / D1 (serial line)    |

At the bottom left of the board, next to the Type-C input, the **small blue board** is the JDY-23 Bluetooth module:

![The JDY-23 Bluetooth module highlighted on the Pinoo Moto board](../assets/moto-kart-bluetooth-jdy23.jpg)

### Data Flow Diagram

```mermaid
graph LR
    PinooCard["Pinoo Moto (Built-in)"] -->|"Built-in (EXT BT CEE)"| Modul["Bluetooth Module"]
```

### Connecting with Your Phone (Pinoo Control Center)

Install the **Pinoo Control Center** app on your phone. A vehicle program (for example the 4x4 car) must be uploaded to the board.

<div class="pinoo-steps" markdown>

### Turn on the board

Power the Pinoo Moto with USB or external power. The Bluetooth module starts broadcasting by itself. There is no pairing password.

### Open the Bluetooth connection in the app

Open the app and choose a tool on the home screen (for example **PinooBot Control**). The Bluetooth connection screen opens.

### Choose the board type

In the **Pinoo Board Selection** section, choose **Moto**, then tap **Search for Pinoo Board**.

### Find the board and connect

In a moment, the list shows a device named **JDY-23 (Pinoo Kart)**. Tap **Quick Connect**.

### Drive

Once connected, the control screen opens: use the **Steering** stick to go left and right, and the **Throttle / Brake** stick to go forward and backward. In the middle there are the **LED** button and **Gear 1–4**. The power button at the top right ends the connection.

</div>

When the board connects or disconnects, it plays a short tune. This tune depends on the code running on the board: you'll hear it if the 4x4 car example is running, but not if your own code doesn't handle these commands.

!!! info "Info"

    Right now, **only PinooBot Control** (gamepad) works for the Moto. The LED, Buzzer, RGB and sensor tools will open once live software for the Moto is ready.

!!! warning "Warning"

    The Bluetooth module shares the serial line (D0 / D1) that is used to talk to the computer. Close the Serial Monitor while uploading code. Data coming from the phone may also show up in the Serial Monitor.

***

## 2. Using It with the Pinoo SDK (Arduino C++)

The code below is a control program that shows the basic use of this component with the **Pinoo SDK**.

!!! info "Info"

    The Pinoo Control Center ends its commands with the `#` character (e.g. `A40#`, `RON#`). If your own code is going to talk to this app, read the data up to the `#`. The example below, however, reads up to the end of the line, so you can try it with any Bluetooth serial terminal app.

```cpp
/**
 * @file Bluetooth.ino
 * @brief Bilingual (TR/EN) example for Pinoo Bluetooth module.
 * 
 * Bu örnek kart üzerindeki özel sokete bağlı Bluetooth modülünün kullanımını gösterir.
 * This example demonstrates usage of the Bluetooth module connected to the dedicated on-board socket.
 */

#include <Pinoo.h>

// Bluetooth module (uses the dedicated on-board RX/TX socket)
Pinoo_Bluetooth bluetooth;

Pinoo_Led led(DOOR1); // As an example, we connected an LED to Door 1

void setup() {
  bluetooth.begin(9600); // Start Bluetooth communication
  led.begin();
}

void loop() {
  // Check if any data has arrived over Bluetooth
  if (bluetooth.available()) {
    String cmd = bluetooth.readString(); // Read up to the end of the line
    
    // Turn the LED on or off depending on the command
    // AC means "on" and KAPAT means "off" in Turkish
    if (cmd == "AC" || cmd == "ON") {
      led.turnOn();
      bluetooth.println("LED turned ON");
    } 
    else if (cmd == "KAPAT" || cmd == "OFF") {
      led.turnOff();
      bluetooth.println("LED turned OFF");
    }
  }
}
```

---
icon: material/gesture-tap-button
---

# What Is the Button Module? How Do You Use It?

The button module is the most basic mechanical digital input part: it lets you give input to the system by hand. When you press the key, it completes the circuit and sends a logic signal to the board. It is often used as a trigger in smart home projects, as a controller in games, or to start and stop devices.

!!! info "Info"

    **Ports it can be plugged into:** Port 1, 2, 3, 4, 5, 6, 7, 8, 9 (digital input). You can see the map of the ports on the [Pinoo ESP32 Board Map](../basics/board-map.md) page.

![Button Module, highlighted in the Pinoo module chart](../assets/modul-buton-modulu.jpg)

***

## 1. Connection and Pin Layout

This module must be connected to a port (door) on the Pinoo ESP32 that has the right features.

| Board Model | Usable Ports (Doors) |
| --- | --- |
| **Pinoo ESP32** | Port 1, 2, 3, 4, 5, 6, 7, 8, 9 |

!!! warning "Watch out"

    Port 10 is the I2C line, so this module can't be plugged in there.

### Connection Diagram

```mermaid
graph LR
    PinooCard["Pinoo ESP32 Board"] -->|"Digital port (1-4 or 6-8)"| RJ11_Kablo["RJ11 Connection Cable"]
    RJ11_Kablo --> Modul["Button Module"]
```

***

## 2. Using It with the Pinoo SDK (Arduino C++)

The code below is an example for this module written with the **Pinoo SDK**. In the example, the button is connected to **Port 2** and the LED module to **Port 1**. You can also open it in Arduino IDE from **File > Examples > Pinoo Modules > Pinoo\_ESP32 > Button**.

```cpp
/**
 * @file Button.ino
 * @brief Pinoo ESP32 Shield — Button module example.
 *
 * This example shows how to read the state of the button module on Port 2
 * and control the LED module on Port 1 with this button.
 *
 * NOTE: Port 1 (D16) and Port 2 (D17) support digital outputs and inputs.
 *
 * Bilingual (TR/EN) button example for Pinoo ESP32 Shield.
 */

#include <Pinoo.h>

#if !defined(ARDUINO_ARCH_ESP32)
  #error "This example is only for Pinoo ESP32 Shield."
#endif

// Button on Port 2 (D17)
Pinoo_Button buton(DOOR2);

// LED on Port 1 (D16)
Pinoo_Led led(DOOR1);

void setup() {
  Serial.begin(115200);

  buton.begin(); // Initialize button
  led.begin();   // Initialize LED
}

void loop() {
  // Check if button is pressed
  bool basili = buton.isPressed();

  if (basili) {
    led.turnOn(); // Turn LED on if button is pressed
    Serial.println("Button Pressed");
  } else {
    led.turnOff(); // Turn LED off if released
  }

  delay(50);
}
```

### What will you see?

In the example, the button is plugged into Port 2 and the LED module into Port 1. When you press the button, the LED lights up and the Serial Monitor (115200 baud) shows `Button Pressed`. When you let go, the LED goes out.

***

## 3. Functions Used

| Function | What does it do? |
| --- | --- |
| `begin()` | Prepares the button pin. |
| `isPressed()` | Returns `true` while the button is pressed. |
| `readValue()` | Gives the raw value of the button (`1` or `0`). |

***

## 4. Common Mistakes

| Symptom | Possible cause | Fix |
| --- | --- | --- |
| Compile error `E13` | The module was set to the I2C port (Port 10) | Use a port between `DOOR1` and `DOOR9` |
| The module doesn't work | The cable is in the wrong port, or the port in the code is different | Compare the cable with `DOORn` in the code |

***

## Next Step

To explore the other modules, see the [Using the Modules](led.md) section. To see which module plugs into which port, look at the [Board Map](../basics/board-map.md) page.

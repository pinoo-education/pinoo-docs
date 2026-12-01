---
icon: material/angle-acute
---

# What Is the Tilt & Vibration Sensor? How Do You Use It?

The Tilt & Vibration Sensor is a digital input module. Thanks to the tiny metal balls inside it, it can tell when the sensor's angle changes or when it gets shaken or bumped. It is often used in earthquake detector projects, burglar alarm systems, or toys that need to know when they have tipped over.

!!! info "Info"

    **Ports it can be plugged into:** Port 1, 2, 3, 4, 5, 6, 7, 8, 9 (digital input). You can see the map of the ports on the [Pinoo ESP32 Board Map](../basics/board-map.md) page.

![Tilt & Vibration Sensor, highlighted on the Pinoo module chart](../assets/modul-egim-darbe-sensoru.jpg)

***

## 1. Connection and Pins

This module must be connected to a port on the Pinoo ESP32 that has the right features.

| Board Model | Ports You Can Use |
| --- | --- |
| **Pinoo ESP32** | Port 1, 2, 3, 4, 5, 6, 7, 8, 9 |

!!! warning "Watch out"

    Port 10 is the I2C line, so this module doesn't go there.

### Connection Diagram

```mermaid
graph LR
    PinooCard["Pinoo ESP32 Board"] -->|"Digital port (1-4 or 6-8)"| RJ11_Kablo["RJ11 Connection Cable"]
    RJ11_Kablo --> Modul["Tilt & Vibration Sensor"]
```

***

## 2. Using It with the Pinoo SDK (Arduino C++)

The code below is an example for this module made with the **Pinoo SDK**. In the example, the module is connected to **Port 2**. You can also open it in the Arduino IDE from **File > Examples > Pinoo Modules > Pinoo\_ESP32 > Tilt**.

```cpp
/**
 * @file Tilt.ino
 * @brief Pinoo ESP32 Shield — Tilt & Vibration Sensor usage example.
 *
 * This example shows how to digitally read the tilt or shock state
 * from the Tilt & Vibration sensor connected to Port 2.
 *
 * Bilingual (TR/EN) Tilt & Vibration Sensor example for Pinoo ESP32 Shield.
 */

#include <Pinoo.h>

#if !defined(ARDUINO_ARCH_ESP32)
  #error "This example is only for Pinoo ESP32 Shield."
#endif

// Tilt sensor on Port 2 (D17)
Pinoo_Tilt tilt(DOOR2);

void setup() {
  Serial.begin(115200);
  tilt.begin(); // Initialize sensor
}

void loop() {
  // Check whether the sensor is tilted or was shaken
  bool egimVar = tilt.isTilted();

  Serial.print("Sensor State: ");
  if (egimVar) {
    Serial.println("TILTED / SHOCK");
  } else {
    Serial.println("BALANCED / NORMAL");
  }

  delay(100);
}
```

### What will you see?

In the Serial Monitor (115200 baud), you'll see `TILTED / SHOCK` when you tilt or shake the sensor, and `BALANCED / NORMAL` when it stays still.

***

## 3. Functions Used

| Function | What does it do? |
| --- | --- |
| `begin()` | Prepares the sensor pin. |
| `isTilted()` | Returns `true` if the sensor is tilted or has been shaken. |
| `readValue()` | Gives the raw value of the sensor. |

***

## 4. Common Mistakes

| Symptom | Possible cause | Solution |
| --- | --- | --- |
| Compile error `E13` | The module was set to the I2C port (Port 10) | Use a port between `DOOR1` and `DOOR9` |
| The module doesn't work | The cable is in the wrong port, or the port in the code is different | Compare the cable with the `DOORn` in your code |

***

## Next Step

To explore other modules, go to the [Using the Modules](led.md) section. To see which module goes into which port, check the [Board Map](../basics/board-map.md) page.

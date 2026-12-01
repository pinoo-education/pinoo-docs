---
icon: material/led-on
---

# What Is the LED Module? How Do You Use It?

The LED module is the most basic output part: it turns electrical energy into light. In our projects, we use it to get visual feedback, to show a state (on/off, an error and so on), or to build a simple lighting system.

!!! info "Info"

    **Ports it can be plugged into:** Port 1, Port 2 (digital). You can see the map of the ports on the [Pinoo Moto Board Map](../basics/board-map.md) page.

![LED modules (green, yellow, red) highlighted in the Pinoo module chart](../assets/moto-modul-led-modulu.jpg)

***

## 1. Connection and Pins

This module must be connected to a port on the Pinoo Moto that has the right features.

| Board Model    | Ports You Can Use |
| -------------- | ----------------- |
| **Pinoo Moto** | Port 1, Port 2    |

### Connection Diagram

```mermaid
graph LR
    PinooCard["Pinoo Moto Board"] -->|"Port 1 or Port 2 (Purple-Green)"| RJ11_Kablo["RJ11 Connection Cable"]
    RJ11_Kablo --> Modul["LED Module"]
```

***

## 2. Using It with the Pinoo SDK (Arduino C++)

The code below is an example for this module written with the **Pinoo SDK**. In the example, the module is connected to **Port 1**. You can also open it in the Arduino IDE from **File > Examples > Pinoo Modules > Pinoo\_Moto > Led**.

```cpp
/**
 * @file Led.ino
 * @brief Bilingual (TR/EN) example for Pinoo Led module.
 * 
 * Bu örnek Door 1'e bağlı bir Led modülünün nasıl kontrol edileceğini gösterir.
 * This example demonstrates how to control a Led module connected to Door 1.
 */

#include <Pinoo.h>

// LED module connected to Door 1
Pinoo_Led led(DOOR1);

void setup() {
  led.begin(); // Initialize the LED
}

void loop() {
  // Turn the LED on
  led.turnOn();
  delay(1000);

  // Turn the LED off
  led.turnOff();
  delay(1000);

  // Toggle the LED state
  led.toggle();
  delay(500);
  led.toggle();
  delay(500);
}
```

### What will you see?

The LED is on for one second and off for one second. Then, with `toggle()`, it blinks twice for half a second.

***

## 3. Functions Used

| Function               | What does it do?                                           |
| ---------------------- | ---------------------------------------------------------- |
| `begin()`              | Gets the LED pin ready. Call it once inside `setup()`.     |
| `turnOn() / turnOff()` | Turns the LED on / off.                                    |
| `toggle()`             | Switches the LED to the opposite state.                    |
| `setBrightness(0-255)` | Sets how bright the LED is.                                |
| `isOn()`               | Returns `true` while the LED is on.                        |

***

## 4. Common Mistakes

| Symptom                 | Possible cause                                                    | Fix                                                                  |
| ----------------------- | ----------------------------------------------------------------- | -------------------------------------------------------------------- |
| Compile error `E13`     | The module was set to a port that is not digital                  | Use `DOOR1` or `DOOR2`                                               |
| The module doesn't work | The cable is in the wrong port, or the code uses a different port | Compare the cable with the `DOORn` written in your code              |
| The LED never lights up | `begin()` was not called, or the LED is plugged in backwards      | Write `led.begin()` inside `setup()` and check the cable connection |

For more fixes, see the [Troubleshooting](../troubleshooting.md) page.

***

## Next Step

To explore other modules, go to the [Using the Modules](led.md) section. To see which module goes into which port, see the [Board Map](../basics/board-map.md) page.

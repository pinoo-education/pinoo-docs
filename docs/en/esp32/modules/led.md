---
icon: material/led-on
---

# What Is the LED Module? How Do You Use It?

The LED module is the most basic output part: it turns electrical energy into light. In our projects, we use it to get visual feedback, to show a state (on/off, an error and so on) or to build a simple lighting system.

!!! info "Info"

    **Ports you can plug it into:** Port 1, 2, 3, 4, 6, 7, 8 (digital). You can see the map of the ports on the [Pinoo ESP32 Board Map](../basics/board-map.md) page.

![LED Module, highlighted on the Pinoo module chart](../assets/modul-led-modulu.jpg)

***

## 1. Connection and Pins

This module must be connected to a port on the Pinoo ESP32 that has the right features (in code, a port is called a DOOR).

| Board Model | Usable Ports (Doors) |
| --- | --- |
| **Pinoo ESP32** | Port 1, 2, 3, 4, 6, 7, 8 |

!!! warning "Watch out"

    Port 5 and Port 9 are input-only ports, which means they can't send a signal to a module. Port 10 is the I2C line. This module doesn't go into those ports.

### Connection Diagram

```mermaid
graph LR
    PinooCard["Pinoo ESP32 board"] -->|"Digital port (1-4 or 6-8)"| RJ11_Kablo["RJ11 connection cable"]
    RJ11_Kablo --> Modul["LED Module"]
```

***

## 2. Using It with the Pinoo SDK (Arduino C++)

The code below is an example for this module written with the **Pinoo SDK**. In the example, the module is connected to **Port 1**. You can also open it in Arduino IDE from **File > Examples > Pinoo Modules > Pinoo\_ESP32 > Led**.

```cpp
/**
 * @file Led.ino
 * @brief Pinoo ESP32 Shield — LED modülü kullanım örneği.
 *
 * Bu örnek Port 1'e bağlı LED modülünü yakıp söndürmeyi (Blink) gösterir.
 *
 * Bilingual (TR/EN) LED module example for Pinoo ESP32 Shield.
 */

#include <Pinoo.h>

#if !defined(ARDUINO_ARCH_ESP32)
  #error "This example is only for Pinoo ESP32 Shield."
#endif

// LED module on Port 1 (Pin A = D16)
Pinoo_Led led(DOOR1);

void setup() {
  led.begin(); // Start the LED module
}

void loop() {
  // Turn the LED on
  led.turnOn();
  delay(1000);

  // Turn the LED off
  led.turnOff();
  delay(1000);

  // Flip the LED state (if it's on it turns off,
  // if it's off it turns on)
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

| Function | What does it do? |
| --- | --- |
| `begin()` | Prepares the LED pin. Called once inside `setup()`. |
| `turnOn() / turnOff()` | Turns the LED on / off. |
| `toggle()` | Flips the LED's state. |
| `setBrightness(0-255)` | Sets the LED's brightness. |
| `isOn()` | Returns `true` if the LED is on. |

***

## 4. Common Mistakes

| Symptom | Possible cause | Fix |
| --- | --- | --- |
| Compile error `E13` | The module was set to a port that isn't digital (Port 5, 9 or 10) | Use `DOOR1`, `DOOR2`, `DOOR3`, `DOOR4`, `DOOR6`, `DOOR7` or `DOOR8` |
| The module doesn't work | The cable is in the wrong port, or the port in the code is different | Compare the cable with the `DOORn` in the code |
| The LED never lights up | `begin()` wasn't called, or the LED is plugged in the wrong way | Write `led.begin()` inside `setup()` and check the cable connection |

***

## Next Step

To explore the other modules, see the [Using the Modules](led.md) section. To see which module goes into which port, see the [Board Map](../basics/board-map.md) page.

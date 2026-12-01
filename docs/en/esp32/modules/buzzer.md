---
icon: material/volume-high
---

# What Is the Buzzer Module? How Do You Use It?

The buzzer module is a small sound output part that we use in our projects to play warning sounds or melodies. It is used in alarm systems, countdown circuits, or to make a sound when a key is pressed.

!!! info "Info"

    **Ports it can be plugged into:** Port 1, 2, 3, 4, 6, 7, 8 (digital). You can see the map of the ports on the [Pinoo ESP32 Board Map](../basics/board-map.md) page.

![Buzzer Module, highlighted in the Pinoo module chart](../assets/modul-buzzer-modulu.jpg)

***

## 1. Connection and Pin Layout

This module must be connected to a port (door) on the Pinoo ESP32 that has the right features.

| Board Model | Usable Ports (Doors) |
| --- | --- |
| **Pinoo ESP32** | Port 1, 2, 3, 4, 6, 7, 8 |

!!! info "Info"

    This module is an **active buzzer**: it has its own oscillator, beeps at a single fixed tone and can only be turned on and off; its frequency can't be changed. For a module plugged into a port, writing `Pinoo_Buzzer buzzer(DOOR3);` is enough: the active type is chosen automatically.

!!! warning "Watch out"

    Port 5 and Port 9 are input-only ports, which means they can't send a signal to the module. Port 10 is the I2C line. This module can't be plugged into those ports.

### Connection Diagram

```mermaid
graph LR
    PinooCard["Pinoo ESP32 Board"] -->|"Digital port (1-4 or 6-8)"| RJ11_Kablo["RJ11 Connection Cable"]
    RJ11_Kablo --> Modul["Buzzer Module"]
```

***

## 2. Using It with the Pinoo SDK (Arduino C++)

The code below is an example for this module written with the **Pinoo SDK**. In the example, the module is connected to **Port 3**. You can also open it in Arduino IDE from **File > Examples > Pinoo Modules > Pinoo\_ESP32 > Buzzer**.

```cpp
/**
 * @file Buzzer.ino
 * @brief Pinoo ESP32 Shield — Buzzer module example.
 *
 * This example shows how to control the Buzzer module (active buzzer) connected to Port 3.
 * An active buzzer beeps at a single fixed tone and can only be turned on and off.
 * When a port (DOOR) is given, the SDK automatically chooses an active buzzer.
 *
 * Bilingual (TR/EN) active buzzer module example for Pinoo ESP32 Shield.
 * The Buzzer module is an active buzzer: a single fixed tone, on/off only.
 */

#include <Pinoo.h>

#if !defined(ARDUINO_ARCH_ESP32)
  #error "This example is only for Pinoo ESP32 Shield."
#endif

// Buzzer module on Port 3 (Pin A = D18)
Pinoo_Buzzer buzzer(DOOR3);

void setup() {
  buzzer.begin(); // Initialize buzzer
}

void loop() {
  // Turn the buzzer on
  buzzer.turnOn();
  delay(500);

  // Turn the buzzer off
  buzzer.turnOff();
  delay(500);

  // A short 200 ms beep
  // (the frequency is ignored on an active buzzer)
  buzzer.playTone(1000, 200);
  delay(1000);
}
```

### What will you see?

The buzzer beeps for half a second, stays quiet for half a second, then plays a short 200-millisecond beep and waits for one second.

***

## 3. Functions Used

| Function | What does it do? |
| --- | --- |
| `begin()` | Prepares the buzzer pin. |
| `turnOn()` | Turns the buzzer on (it beeps nonstop). |
| `turnOff() / stop()` | Turns the buzzer off. |
| `playTone(frequency, duration)` | Beeps for the given time (ms) and waits. On an active buzzer, the frequency value is ignored. |

***

## 4. Common Mistakes

| Symptom | Possible cause | Fix |
| --- | --- | --- |
| Compile error `E13` | The module was set to a port that isn't digital (Port 5, 9 or 10) | Use `DOOR1`, `DOOR2`, `DOOR3`, `DOOR4`, `DOOR6`, `DOOR7` or `DOOR8` |
| The module doesn't work | The cable is in the wrong port, or the port in the code is different | Compare the cable with `DOORn` in the code |
| No melody, always the same sound | The module is an active buzzer, its frequency can't be changed | You need a passive buzzer for different notes. The Pinoo ESP32 has no built-in buzzer |

***

## Next Step

To explore the other modules, see the [Using the Modules](led.md) section. To see which module plugs into which port, look at the [Board Map](../basics/board-map.md) page.

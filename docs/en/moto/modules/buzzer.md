---
icon: material/volume-high
---

# What Is the Buzzer Module? How Do You Use It?

The buzzer module is a small sound output part that we use in our projects to give sound alerts. It is used in alarm systems, in countdown circuits, or to make a sound when a key is pressed.

!!! info "Info"

    **Ports it can be plugged into:** Port 1, Port 2 (digital). You can see the map of the ports on the [Pinoo Moto Board Map](../basics/board-map.md) page.

![The buzzer module highlighted in the Pinoo module chart](../assets/moto-modul-buzzer-modulu.jpg)

***

## 1. Connection and Pins

This module must be connected to a port on the Pinoo Moto that has the right features.

| Board Model    | Ports You Can Use |
| -------------- | ----------------- |
| **Pinoo Moto** | Port 1, Port 2    |

!!! warning "Watch out"

    This module is an **active buzzer**: it has its own oscillator, it beeps at one fixed tone and can only be switched on and off. You can't change its frequency. For a module plugged into a port, just write `Pinoo_Buzzer buzzer(DOOR2);` and the active type is chosen automatically. If you want to play melodies with different frequencies, use the **built-in passive buzzer** on the board, see [Built-in Buzzer](../onboard/buzzer.md).

### Connection Diagram

```mermaid
graph LR
    PinooCard["Pinoo Moto Board"] -->|"Port 1 or Port 2 (Purple-Green)"| RJ11_Kablo["RJ11 Connection Cable"]
    RJ11_Kablo --> Modul["Buzzer Module"]
```

***

## 2. Using It with the Pinoo SDK (Arduino C++)

The code below is an example for this module written with the **Pinoo SDK**. In the example, the module is connected to **Port 2**. You can also open it in the Arduino IDE from **File > Examples > Pinoo Modules > Pinoo\_Moto > Buzzer**.

```cpp
/**
 * @file Buzzer.ino
 * @brief Bilingual (TR/EN) example for Pinoo Buzzer module.
 * 
 * Bu örnek Door 2'ye bağlı Buzzer modülünün (aktif buzzer) nasıl kontrol edileceğini gösterir.
 * Aktif buzzer tek bir sabit tonda öter, yalnızca açılır ve kapanır.
 * Kartın üzerindeki dahili buzzer pasiftir ve farklı frekanslarda melodi çalabilir:
 * onun için Internal_Components örneğine bak.
 * 
 * This example demonstrates how to control the Buzzer module (active buzzer) connected to Door 2.
 * An active buzzer makes a single fixed tone, it can only be switched on and off.
 * The on-board buzzer is passive and can play different frequencies: see the
 * Internal_Components example.
 */

#include <Pinoo.h>

// Buzzer module connected to Door 2
// A Door means the external module, so ACTIVE_BUZZER is selected automatically.
Pinoo_Buzzer buzzer(DOOR2);

void setup() {
  buzzer.begin(); // Initialize the buzzer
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

| Function                    | What does it do?                                                                       |
| --------------------------- | -------------------------------------------------------------------------------------- |
| `begin()`                   | Gets the buzzer pin ready.                                                             |
| `turnOn()`                  | Turns the buzzer on (it keeps beeping).                                                |
| `turnOff() / stop()`        | Turns the buzzer off.                                                                  |
| `playTone(frequency, time)` | Beeps for the given time (ms) and waits. The frequency is ignored on an active buzzer. |

***

## 4. Common Mistakes

| Symptom                          | Possible cause                                                    | Fix                                                     |
| -------------------------------- | ----------------------------------------------------------------- | ------------------------------------------------------- |
| Compile error `E13`              | The module was set to a port that is not digital                  | Use `DOOR1` or `DOOR2`                                  |
| The module doesn't work          | The cable is in the wrong port, or the code uses a different port | Compare the cable with the `DOORn` written in your code |
| No melody, always the same sound | The module is an active buzzer, its frequency can't be changed    | For melodies, use the board's built-in passive buzzer   |

For more fixes, see the [Troubleshooting](../troubleshooting.md) page.

***

## Next Step

To explore other modules, go to the [Using the Modules](led.md) section. To see which module goes into which port, see the [Board Map](../basics/board-map.md) page.

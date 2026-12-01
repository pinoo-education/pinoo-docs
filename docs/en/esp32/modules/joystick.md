---
icon: material/gamepad-variant
---

# What Is a Joystick? How Do You Use It?

The joystick module is an analog input module, usually used to control movement in two directions (on the X and Y axes). Inside, it has two potentiometers that measure movement in the X and Y directions. It's used to steer robots, point cameras or play simple games on a screen.

!!! info "Info"

    **Ports you can plug it into:** Port 6, 7, 8 (two analog). You can see the map of the ports on the [Pinoo ESP32 Board Map](../basics/board-map.md) page.

![Joystick, highlighted on the Pinoo module chart](../assets/modul-joystick.jpg)

***

## 1. Connection and Pins

This module must be connected to a port on the Pinoo ESP32 that has the right features (in code, a port is called a DOOR).

| Board Model | Usable Ports (Doors) |
| --- | --- |
| **Pinoo ESP32** | Port 6, 7, 8 |

!!! warning "Watch out"

    This module uses two analog signals (pin4 and pin2 of the port). When Wi-Fi is on, **Port 6 and Port 7** can't read analog values (ADC2). For projects connected to the internet, use **Port 8**.

### Connection Diagram

```mermaid
graph LR
    PinooCard["Pinoo ESP32 board"] -->|"Analog port (5, 6, 7, 8, 9)"| RJ11_Kablo["RJ11 connection cable"]
    RJ11_Kablo --> Modul["Joystick"]
```

***

## 2. Using It with the Pinoo SDK (Arduino C++)

The code below is an example for this module written with the **Pinoo SDK**. In the example, the module is connected to **Port 7**. You can also open it in Arduino IDE from **File > Examples > Pinoo Modules > Pinoo\_ESP32 > Joystick**.

```cpp
/**
 * @file Joystick.ino
 * @brief Pinoo ESP32 Shield — Joystick modülü kullanım örneği.
 *
 * Bu örnek Port 7'ye bağlı Joystick modülünün X ve Y eksen analog 
 * değerlerini okumayı gösterir.
 *
 * UYARI: Joystick modülü çift analog okuma gerektirir. Port 7 (D25/D26)
 * her iki pinde de ADC (analog giriş) desteği sunar.
 *
 * Bilingual (TR/EN) Joystick module example for Pinoo ESP32 Shield.
 */

#include <Pinoo.h>

#if !defined(ARDUINO_ARCH_ESP32)
  #error "This example is only for Pinoo ESP32 Shield."
#endif

// Joystick on Port 7 (X = D25, Y = D26)
Pinoo_Joystick joystick(DOOR7);

void setup() {
  Serial.begin(115200);
  joystick.begin(); // Start the joystick
}

void loop() {
  // Read the X and Y axis values
  // (scaled automatically to 0 - 1023)
  int xVal = joystick.getX();
  int yVal = joystick.getY();

  // Check whether the joystick button is pressed
  // (true = pressed)
  bool butonBasili = joystick.isButtonPressed();

  Serial.print("X Axis: ");
  Serial.print(xVal);
  Serial.print(" | Y Axis: ");
  Serial.print(yVal);
  Serial.print(" | Button: ");
  Serial.println(butonBasili ? "PRESSED" : "RELEASED");

  delay(100);
}
```

### What will you see?

The Serial Monitor (115200 baud) shows the X and Y axis values and the state of the button. As you move the stick, the values change.

***

## 3. Functions Used

| Function | What does it do? |
| --- | --- |
| `begin()` | Prepares the joystick pins. |
| `getX() / getY()` | Gives the position on the X and Y axes. |
| `isButtonPressed()` | Returns `true` if the button in the middle of the joystick is pressed. |

***

## 4. Common Mistakes

| Symptom | Possible cause | Fix |
| --- | --- | --- |
| Compile error `E04` | The module needs a port with two analog inputs | Use `DOOR6`, `DOOR7` or `DOOR8` |
| The module doesn't work | The cable is in the wrong port, or the port in the code is different | Compare the cable with the `DOORn` in the code |

***

## Next Step

To explore the other modules, see the [Using the Modules](led.md) section. To see which module goes into which port, see the [Board Map](../basics/board-map.md) page.

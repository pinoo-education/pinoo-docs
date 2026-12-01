---
icon: material/gamepad-variant
---

# What Is the Joystick? How Do You Use It?

The joystick module is an analog input module that is usually used to control movement in two directions (on the X and Y axes). Inside, it has two potentiometers that measure movement in the X and Y directions. It is used to steer robots, to point cameras, or to play simple games on a screen.

!!! info "Info"

    **Ports it can be plugged into:** Port 3, Port 4 (analog). You can see the map of the ports on the [Pinoo Moto Board Map](../basics/board-map.md) page.

![The joystick highlighted in the Pinoo module chart](../assets/moto-modul-joystick.jpg)

***

## 1. Connection and Pins

This module must be connected to a port on the Pinoo Moto that has the right features.

| Board Model    | Ports You Can Use |
| -------------- | ----------------- |
| **Pinoo Moto** | Port 3, Port 4    |

!!! warning "Watch out"

    The joystick uses two analog pins (the X axis is pin4 of the port, the Y axis is pin2). That's why it only goes into **Port 3** or **Port 4**.

### Connection Diagram

```mermaid
graph LR
    PinooCard["Pinoo Moto Board"] -->|"Port 3 (Red-Yellow) or Port 4 (Red-White)"| RJ11_Kablo["RJ11 Connection Cable"]
    RJ11_Kablo --> Modul["Joystick Module"]
```

***

## 2. Using It with the Pinoo SDK (Arduino C++)

The code below is an example for this module written with the **Pinoo SDK**. In the example, the module is connected to **Port 3**. You can also open it in the Arduino IDE from **File > Examples > Pinoo Modules > Pinoo\_Moto > Joystick**.

```cpp
/**
 * @file Joystick.ino
 * @brief Bilingual (TR/EN) example for Pinoo Joystick module.
 * 
 * Bu örnek Door 3'e bağlı Joystick modülünün kullanımını gösterir.
 * This example demonstrates usage of Joystick module connected to Door 3.
 */

#include <Pinoo.h>

// Joystick connected to Door 3 (Dual Analog)
Pinoo_Joystick joystick(DOOR3);

void setup() {
  Serial.begin(9600);
  joystick.begin(); // Initialize the joystick
}

void loop() {
  // Read the X and Y axis values
  int xVal = joystick.getX();
  int yVal = joystick.getY();

  // Print the values to the Serial Monitor
  Serial.print("Joystick X: ");
  Serial.print(xVal);
  Serial.print(" | Y: ");
  Serial.println(yVal);

  delay(200);
}
```

### What will you see?

The Serial Monitor shows `Joystick X: .. | Y: ..`. The values change as you move the stick.

***

## 3. Functions Used

| Function            | What does it do?                                                          |
| ------------------- | ------------------------------------------------------------------------- |
| `begin()`           | Gets the joystick pins ready.                                             |
| `getX() / getY()`   | Gives the position on the X and Y axes.                                   |
| `isButtonPressed()` | Returns `true` while the button in the middle of the joystick is pressed. |

***

## 4. Common Mistakes

| Symptom                 | Possible cause                                                    | Fix                                                     |
| ----------------------- | ----------------------------------------------------------------- | ------------------------------------------------------- |
| Compile error `E04`     | The joystick needs a port with two analog inputs                  | Use `DOOR3` or `DOOR4`                                  |
| The module doesn't work | The cable is in the wrong port, or the code uses a different port | Compare the cable with the `DOORn` written in your code |

For more fixes, see the [Troubleshooting](../troubleshooting.md) page.

***

## Next Step

To explore other modules, go to the [Using the Modules](led.md) section. To see which module goes into which port, see the [Board Map](../basics/board-map.md) page.

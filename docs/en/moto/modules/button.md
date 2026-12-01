---
icon: material/gesture-tap-button
---

# What Is the Button Module? How Do You Use It?

The button module is the most basic mechanical digital input. It lets the user give input to the system by hand. When you press the key, it completes the circuit and sends a logic signal to the board. It is often used as a trigger in smart home projects, as a controller in games, or to start and stop devices.

!!! info "Info"

    **Ports it can be plugged into:** Port 1, Port 2 (digital). You can see the map of the ports on the [Pinoo Moto Board Map](../basics/board-map.md) page.

![The button module highlighted in the Pinoo module chart](../assets/moto-modul-buton-modulu.jpg)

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
    RJ11_Kablo --> Modul["Button Module"]
```

***

## 2. Using It with the Pinoo SDK (Arduino C++)

The code below is an example for this module written with the **Pinoo SDK**. In the example, the module is connected to **Port 1**. You can also open it in the Arduino IDE from **File > Examples > Pinoo Modules > Pinoo\_Moto > Button**.

```cpp
/**
 * @file Button.ino
 * @brief Example for the Pinoo Button module.
 * 
 * This example shows how to use the Button module connected to Door 1.
 */

#include <Pinoo.h>

// Button module connected to Door 1 (Digital)
Pinoo_Button button(DOOR1);

void setup() {
  Serial.begin(9600);
  button.begin(); // Initialize the button
}

void loop() {
  // Check if the button is pressed
  bool pressed = button.isPressed();

  Serial.print("Button State: ");
  if (pressed) {
    Serial.println("PRESSED");
  } else {
    Serial.println("RELEASED");
  }

  delay(100);
}
```

### What will you see?

In the Serial Monitor (9600 baud), you'll see `PRESSED` when you press the button and `RELEASED` when you let go.

***

## 3. Functions Used

| Function      | What does it do?                                    |
| ------------- | --------------------------------------------------- |
| `begin()`     | Gets the button pin ready.                          |
| `isPressed()` | Returns `true` while the button is pressed.         |
| `readValue()` | Gives the raw value of the button (`1` or `0`).     |

***

## 4. Common Mistakes

| Symptom                 | Possible cause                                                     | Fix                                                       |
| ----------------------- | ------------------------------------------------------------------ | --------------------------------------------------------- |
| Compile error `E13`     | The module was set to a port that is not digital                   | Use `DOOR1` or `DOOR2`                                    |
| The module doesn't work | The cable is in the wrong port, or the code uses a different port  | Compare the cable with the `DOORn` written in your code   |

For more fixes, see the [Troubleshooting](../troubleshooting.md) page.

***

## Next Step

To explore other modules, go to the [Using the Modules](led.md) section. To see which module goes into which port, see the [Board Map](../basics/board-map.md) page.

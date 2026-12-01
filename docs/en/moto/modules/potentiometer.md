---
icon: material/knob
---

# What Is the Potentiometer? How Do You Use It?

The potentiometer module is an adjustable resistor: you turn it by hand to change its resistance. It works by changing the voltage that goes to the board, and it is an analog input part. It is widely used as a control in robot arm joints, in radio-style volume and brightness knobs, and in all kinds of games.

!!! info "Info"

    **Ports it can be plugged into:** Port 3, Port 4 (analog). You can see the map of the ports on the [Pinoo Moto Board Map](../basics/board-map.md) page.

![The potentiometer highlighted in the Pinoo module chart](../assets/moto-modul-potansiyometre.jpg)

***

## 1. Connection and Pins

This module must be connected to a port on the Pinoo Moto that has the right features.

| Board Model    | Ports You Can Use |
| -------------- | ----------------- |
| **Pinoo Moto** | Port 3, Port 4    |

### Connection Diagram

```mermaid
graph LR
    PinooCard["Pinoo Moto Board"] -->|"Port 3 (Red-Yellow) or Port 4 (Red-White)"| RJ11_Kablo["RJ11 Connection Cable"]
    RJ11_Kablo --> Modul["Potentiometer Module"]
```

***

## 2. Using It with the Pinoo SDK (Arduino C++)

The code below is an example for this module written with the **Pinoo SDK**. In the example, the module is connected to **Port 3**. You can also open it in the Arduino IDE from **File > Examples > Pinoo Modules > Pinoo\_Moto > Potentiometer**.

```cpp
/**
 * @file Potentiometer.ino
 * @brief Bilingual (TR/EN) example for Pinoo Potentiometer module.
 * 
 * Bu örnek Door 3'e bağlı Potansiyometre modülünün kullanımını gösterir.
 * This example demonstrates usage of Potentiometer module connected to Door 3.
 */

#include <Pinoo.h>

// Potentiometer connected to Door 3 (Analog)
Pinoo_Potentiometer pot(DOOR3);

void setup() {
  Serial.begin(9600);
  pot.begin(); // Initialize the potentiometer
}

void loop() {
  // Read the raw value and the position as a percentage
  int raw = pot.readValue();
  int percent = pot.getValuePercentage();

  Serial.print("Potentiometer: ");
  Serial.print(raw);
  Serial.print(" (");
  Serial.print(percent);
  Serial.println("%)");

  delay(200);
}
```

### What will you see?

The Serial Monitor shows `Potentiometer: raw value (percent%)`. The value changes as you turn the knob.

***

## 3. Functions Used

| Function               | What does it do?                                |
| ---------------------- | ----------------------------------------------- |
| `begin()`              | Gets the potentiometer pin ready.               |
| `readValue()`          | Gives the raw analog value.                     |
| `getValuePercentage()` | Gives the position of the knob as a percentage (%). |

***

## 4. Common Mistakes

| Symptom                 | Possible cause                                                    | Fix                                                     |
| ----------------------- | ----------------------------------------------------------------- | ------------------------------------------------------- |
| Compile error `E01`     | The module was set to a port that is not analog                   | Use `DOOR3` or `DOOR4`                                  |
| The module doesn't work | The cable is in the wrong port, or the code uses a different port | Compare the cable with the `DOORn` written in your code |

For more fixes, see the [Troubleshooting](../troubleshooting.md) page.

***

## Next Step

To explore other modules, go to the [Using the Modules](led.md) section. To see which module goes into which port, see the [Board Map](../basics/board-map.md) page.

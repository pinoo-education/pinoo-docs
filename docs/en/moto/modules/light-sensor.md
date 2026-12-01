---
icon: material/brightness-6
---

# What Is the Light Intensity Sensor? How Do You Use It?

The Light Intensity Sensor (LDR - Light Dependent Resistor) is an analog input sensor whose resistance changes with the amount of light falling on it (its lux value). This way, it can tell whether the place around it is bright or dark. It is often used in smart street light projects, day-night detector circuits, or solar panel systems that follow the light.

!!! info "Info"

    **Ports it can be plugged into:** Port 3, Port 4 (analog). You can see the map of the ports on the [Pinoo Moto Board Map](../basics/board-map.md) page.

![The light intensity (LDR) sensor highlighted in the Pinoo module chart](../assets/moto-modul-isik-siddeti-sensoru.jpg)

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
    RJ11_Kablo --> Modul["Light Intensity (LDR) Sensor"]
```

***

## 2. Using It with the Pinoo SDK (Arduino C++)

The code below is an example for this module written with the **Pinoo SDK**. In the example, the module is connected to **Port 3**. You can also open it in the Arduino IDE from **File > Examples > Pinoo Modules > Pinoo\_Moto > Ldr**.

```cpp
/**
 * @file Ldr.ino
 * @brief Bilingual (TR/EN) example for Pinoo Ldr light sensor module.
 * 
 * Bu örnek Door 3'e bağlı Işık (LDR) Sensörü modülünün kullanımını gösterir.
 * This example demonstrates usage of Light (LDR) Sensor module connected to Door 3.
 */

#include <Pinoo.h>

// Light Sensor connected to Door 3 (Analog)
Pinoo_Ldr ldr(DOOR3);

void setup() {
  Serial.begin(9600);
  ldr.begin(); // Initialize the LDR
}

void loop() {
  // Read the raw and percentage light levels
  int raw = ldr.readValue();
  int percent = ldr.getLightPercentage();

  // Print the values to the Serial Monitor
  Serial.print("Light: ");
  Serial.print(raw);
  Serial.print(" (");
  Serial.print(percent);
  Serial.println("%)");

  delay(500);
}
```

### What will you see?

Every half second, the Serial Monitor shows `Light: raw value (percent%)`. When you cover the sensor with your hand, the value changes.

***

## 3. Functions Used

| Function               | What does it do?                           |
| ---------------------- | ------------------------------------------ |
| `begin()`              | Gets the sensor pin ready.                 |
| `readValue()`          | Gives the raw analog value.                |
| `getLightPercentage()` | Gives the light level as a percentage (%). |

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

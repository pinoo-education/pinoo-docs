---
icon: material/water
---

# What Is the Water Level Sensor? How Do You Use It?

The Water Level Sensor is an analog input sensor. It has parallel copper lines on it, and it measures how the resistance changes when these lines touch water. It is used to find out how high the water is in rain alarm projects, water tank level checks, or smart farming irrigation systems.

!!! info "Info"

    **Ports it can be plugged into:** Port 3, Port 4 (analog). You can see the map of the ports on the [Pinoo Moto Board Map](../basics/board-map.md) page.

![The water level sensor highlighted in the Pinoo module chart](../assets/moto-modul-su-seviye-sensoru.jpg)

***

## 1. Connection and Pins

This module must be connected to a port on the Pinoo Moto that has the right features.

| Board Model    | Ports You Can Use |
| -------------- | ----------------- |
| **Pinoo Moto** | Port 3, Port 4    |

!!! warning "Warning"

    Don't put the electronic part of the sensor in water. Only the bottom part with the copper lines should touch the water.

### Connection Diagram

```mermaid
graph LR
    PinooCard["Pinoo Moto Board"] -->|"Port 3 (Red-Yellow) or Port 4 (Red-White)"| RJ11_Kablo["RJ11 Connection Cable"]
    RJ11_Kablo --> Modul["Water Level Sensor"]
```

***

## 2. Using It with the Pinoo SDK (Arduino C++)

The code below is an example for this module written with the **Pinoo SDK**. In the example, the module is connected to **Port 3**. You can also open it in the Arduino IDE from **File > Examples > Pinoo Modules > Pinoo\_Moto > WaterSensor**.

```cpp
/**
 * @file WaterSensor.ino
 * @brief Bilingual (TR/EN) example for Pinoo Water Sensor module.
 * 
 * Bu örnek Door 3'e bağlı Su Seviyesi Sensörü modülünün kullanımını gösterir.
 * This example demonstrates usage of Water Level Sensor module connected to Door 3.
 */

#include <Pinoo.h>

// Water Level Sensor connected to Door 3 (Analog)
Pinoo_WaterSensor waterSensor(DOOR3);

void setup() {
  Serial.begin(9600);
  waterSensor.begin(); // Initialize the sensor
}

void loop() {
  // Read the raw analog water level value
  int level = waterSensor.readValue();

  // Print the value to the Serial Monitor
  Serial.print("Water Level: ");
  Serial.println(level);

  delay(200);
}
```

### What will you see?

In the Serial Monitor, you'll see `Water Level: value`. The value changes as you dip the sensor deeper into the water.

***

## 3. Functions Used

| Function      | What does it do?                                                                         |
| ------------- | ---------------------------------------------------------------------------------------- |
| `begin()`     | Gets the sensor pin ready.                                                               |
| `readValue()` | Gives the raw analog value. The value changes as more of the sensor goes into the water. |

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

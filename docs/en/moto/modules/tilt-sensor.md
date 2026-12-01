---
icon: material/angle-acute
---

# What Is the Tilt & Vibration Sensor? How Do You Use It?

The Tilt and Vibration Sensor is a digital input module. Thanks to the small metal balls inside it, it notices when the sensor's angle changes or when it is shaken or bumped. It is often used in earthquake detector projects, burglar alarm systems, or to detect when a toy falls over.

!!! info "Info"

    **Ports it can be plugged into:** Port 1, Port 2 (digital). You can see the map of the ports on the [Pinoo Moto Board Map](../basics/board-map.md) page.

![The tilt and vibration sensor highlighted in the Pinoo module chart](../assets/moto-modul-egim-darbe-sensoru.jpg)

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
    RJ11_Kablo --> Modul["Tilt and Vibration Sensor"]
```

***

## 2. Using It with the Pinoo SDK (Arduino C++)

The code below is an example for this module written with the **Pinoo SDK**. In the example, the module is connected to **Port 1**. You can also open it in the Arduino IDE from **File > Examples > Pinoo Modules > Pinoo\_Moto > Tilt**.

```cpp
/**
 * @file Tilt.ino
 * @brief Bilingual (TR/EN) example for Pinoo Tilt/Vibration Sensor module.
 * 
 * Bu örnek Door 1'e bağlı Eğim ve Darbe Sensörünün kullanımını gösterir.
 * This example demonstrates usage of Tilt and Vibration Sensor connected to Door 1.
 */

#include <Pinoo.h>

// Tilt sensor connected to Door 1 (Digital)
Pinoo_Tilt tiltSensor(DOOR1);

void setup() {
  Serial.begin(9600);
  tiltSensor.begin(); // Initialize the sensor
}

void loop() {
  // Check if the sensor is tilted or shaken
  bool tilted = tiltSensor.isTilted();

  Serial.print("Sensor State: ");
  if (tilted) {
    Serial.println("TILT DETECTED");
  } else {
    Serial.println("NORMAL");
  }

  delay(100);
}
```

### What will you see?

In the Serial Monitor, you'll see `TILT DETECTED` when you tilt or shake the sensor, and `NORMAL` while it stays still.

***

## 3. Functions Used

| Function      | What does it do?                                          |
| ------------- | --------------------------------------------------------- |
| `begin()`     | Gets the sensor pin ready.                                |
| `isTilted()`  | Returns `true` if the sensor is tilted or has been shaken. |
| `readValue()` | Gives the raw value of the sensor.                        |

***

## 4. Common Mistakes

| Symptom                 | Possible cause                                                    | Fix                                                     |
| ----------------------- | ----------------------------------------------------------------- | ------------------------------------------------------- |
| Compile error `E13`     | The module was set to a port that is not digital                  | Use `DOOR1` or `DOOR2`                                  |
| The module doesn't work | The cable is in the wrong port, or the code uses a different port | Compare the cable with the `DOORn` written in your code |

For more fixes, see the [Troubleshooting](../troubleshooting.md) page.

***

## Next Step

To explore other modules, go to the [Using the Modules](led.md) section. To see which module goes into which port, see the [Board Map](../basics/board-map.md) page.

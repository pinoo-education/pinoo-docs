---
icon: material/motion-sensor
---

# What Is the Motion Sensor? How Do You Use It?

The Motion Sensor (PIR - Passive Infrared Sensor) is a digital input sensor that detects whether something is moving nearby. It does this by sensing the infrared waves (changes in heat) given off by living things in its field of view. It is often used in smart home lighting, automatic door systems, or security alarm projects.

!!! info "Info"

    **Ports it can be plugged into:** Port 1, Port 2 (digital). You can see the map of the ports on the [Pinoo Moto Board Map](../basics/board-map.md) page.

![The motion (PIR) sensor highlighted in the Pinoo module chart](../assets/moto-modul-hareket-sensoru.jpg)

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
    RJ11_Kablo --> Modul["Motion (PIR) Sensor"]
```

***

## 2. Using It with the Pinoo SDK (Arduino C++)

The code below is an example for this module written with the **Pinoo SDK**. In the example, the module is connected to **Port 1**. You can also open it in the Arduino IDE from **File > Examples > Pinoo Modules > Pinoo\_Moto > Pir**.

```cpp
/**
 * @file Pir.ino
 * @brief Bilingual (TR/EN) example for Pinoo PIR Motion Sensor module.
 * 
 * Bu örnek Door 1'e bağlı PIR Hareket Sensörünün kullanımını gösterir.
 * This example demonstrates usage of PIR Motion Sensor connected to Door 1.
 */

#include <Pinoo.h>

// PIR Motion Sensor connected to Door 1 (Digital)
Pinoo_Pir motionSensor(DOOR1);

void setup() {
  Serial.begin(9600);
  motionSensor.begin(); // Initialize the sensor
}

void loop() {
  // Check if motion is detected
  bool motion = motionSensor.isMotionDetected();

  if (motion) {
    Serial.println("MOTION DETECTED");
  } else {
    Serial.println("NO MOTION");
  }

  delay(250);
}
```

### What will you see?

The Serial Monitor shows `MOTION DETECTED` when motion is detected, and `NO MOTION` when it isn't.

***

## 3. Functions Used

| Function             | What does it do?                                                   |
| -------------------- | ------------------------------------------------------------------ |
| `begin()`            | Gets the sensor pin ready.                                         |
| `isMotionDetected()` | Returns `true` if motion is detected.                              |
| `readValue()`        | Gives the raw value of the sensor (`1` for motion, `0` for none).  |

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

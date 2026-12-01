---
icon: material/motion-sensor
---

# What Is the Motion Sensor? How Do You Use It?

The Motion Sensor (PIR - Passive Infrared Sensor) is a digital input sensor that detects whether something is moving nearby by sensing the infrared waves (heat changes) given off by living things in its field of view. It's often used in smart home lighting, automatic door systems and security alarm projects.

!!! info "Info"

    **Ports you can plug it into:** Port 1, 2, 3, 4, 5, 6, 7, 8, 9 (digital input). You can see the map of the ports on the [Pinoo ESP32 Board Map](../basics/board-map.md) page.

![Motion Sensor, highlighted on the Pinoo module chart](../assets/modul-hareket-sensoru.jpg)

***

## 1. Connection and Pins

This module must be connected to a port on the Pinoo ESP32 that has the right features (in code, a port is called a DOOR).

| Board Model | Usable Ports (Doors) |
| --- | --- |
| **Pinoo ESP32** | Port 1, 2, 3, 4, 5, 6, 7, 8, 9 |

!!! warning "Watch out"

    Port 10 is the I2C line, so this module doesn't go there.

### Connection Diagram

```mermaid
graph LR
    PinooCard["Pinoo ESP32 board"] -->|"Digital port (1-4 or 6-8)"| RJ11_Kablo["RJ11 connection cable"]
    RJ11_Kablo --> Modul["Motion Sensor"]
```

***

## 2. Using It with the Pinoo SDK (Arduino C++)

The code below is an example for this module written with the **Pinoo SDK**. In the example, the module is connected to **Port 1**. You can also open it in Arduino IDE from **File > Examples > Pinoo Modules > Pinoo\_ESP32 > Pir**.

```cpp
/**
 * @file Pir.ino
 * @brief Pinoo ESP32 Shield — PIR Hareket Sensörü kullanım örneği.
 *
 * Bu örnek Port 1'e bağlı PIR Hareket Sensöründen gelen dijital sinyali
 * okuyarak ortamda bir hareket olup olmadığını algılamayı gösterir.
 *
 * Bilingual (TR/EN) PIR Motion Sensor example for Pinoo ESP32 Shield.
 */

#include <Pinoo.h>

#if !defined(ARDUINO_ARCH_ESP32)
  #error "This example is only for Pinoo ESP32 Shield."
#endif

// PIR Motion Sensor on Port 1 (D16)
Pinoo_Pir pir(DOOR1);

void setup() {
  Serial.begin(115200);
  pir.begin(); // Start the PIR sensor
}

void loop() {
  // Check whether motion was detected
  bool hareketVar = pir.isMotionDetected();

  if (hareketVar) {
    Serial.println("MOTION DETECTED!");
  } else {
    Serial.println("No motion.");
  }

  delay(250);
}
```

### What will you see?

The Serial Monitor (115200 baud) shows `MOTION DETECTED!` when motion is detected, and `No motion.` when it isn't.

***

## 3. Functions Used

| Function | What does it do? |
| --- | --- |
| `begin()` | Prepares the sensor pin. |
| `isMotionDetected()` | Returns `true` if motion is detected. |
| `readValue()` | Gives the sensor's raw value (`1` motion, `0` no motion). |

***

## 4. Common Mistakes

| Symptom | Possible cause | Fix |
| --- | --- | --- |
| Compile error `E13` | The module was set to the I2C port (Port 10) | Use a port from `DOOR1` to `DOOR9` |
| The module doesn't work | The cable is in the wrong port, or the port in the code is different | Compare the cable with the `DOORn` in the code |

***

## Next Step

To explore the other modules, see the [Using the Modules](led.md) section. To see which module goes into which port, see the [Board Map](../basics/board-map.md) page.

---
icon: material/ruler
---

# What Is the Ultrasonic Distance Sensor? How Do You Use It?

The ultrasonic distance sensor (HC-SR04) sends out a high-pitched sound that human ears can't hear, and measures how long the sound takes to hit an object and bounce back. From this time, it works out how far away the object is, in centimeters. It's used in robots that avoid obstacles, and in projects like parking sensors and level measuring.

!!! info "Info"

    **Ports you can plug it into:** Port 3, 4, 6, 7, 8 (digital, two signals). You can see the map of the ports on the [Pinoo ESP32 Board Map](../basics/board-map.md) page.

![Ultrasonic Distance Sensor, highlighted on the Pinoo module chart](../assets/modul-ultrasonik-mesafe-sensoru.jpg)

***

## 1. Connection and Pins

This module must be connected to a port on the Pinoo ESP32 that has the right features (in code, a port is called a DOOR).

| Board Model | Usable Ports (Doors) |
| --- | --- |
| **Pinoo ESP32** | Port 3, 4, 6, 7, 8 |

!!! warning "Watch out"

    The ultrasonic sensor uses two digital pins: **TRIG** (sends the sound, pin2 of the port) and **ECHO** (listens for the echo, pin4 of the port). That's why it goes into digital ports with two signals. The sensor works with 5V, so pick **Port 3, 4 or 7**, which give 5V; Port 6 and 8 give the module 3.3V.

### Connection Diagram

```mermaid
graph LR
    PinooCard["Pinoo ESP32 board"] -->|"Digital port with two signals (3, 4, 6, 7, 8)"| RJ11_Kablo["RJ11 connection cable"]
    RJ11_Kablo --> Modul["Ultrasonic Distance Sensor"]
```

***

## 2. Using It with the Pinoo SDK (Arduino C++)

The code below is an example for this module written with the **Pinoo SDK**. In the example, the module is connected to **Port 7**. You can also open it in Arduino IDE from **File > Examples > Pinoo Modules > Pinoo\_ESP32 > DistanceSensor**.

```cpp
/**
 * @file DistanceSensor.ino
 * @brief Pinoo ESP32 Shield — Mesafe sensörü kullanım örneği.
 *
 * Bu örnek Port 7'ye bağlı ultrasonik mesafe sensöründen (HC-SR04) 
 * santimetre cinsinden mesafe ölçmeyi gösterir.
 *
 * UYARI: Port 7 çift yönlü dijital/analog pindir (Trig=D25, Echo=D26).
 *
 * Bilingual (TR/EN) ultrasonic distance sensor example for Pinoo ESP32 Shield.
 */

#include <Pinoo.h>

#if !defined(ARDUINO_ARCH_ESP32)
  #error "This example is only for Pinoo ESP32 Shield."
#endif

// Distance sensor on Port 7 (Trig=D25, Echo=D26)
Pinoo_DistanceSensor mesafe(DOOR7);

void setup() {
  Serial.begin(115200);
  mesafe.begin(); // Start the sensor
}

void loop() {
  // Measure the distance in centimeters
  float cm = mesafe.getDistance();

  Serial.print("Distance: ");
  Serial.print(cm);
  Serial.println(" cm");

  delay(200);
}
```

### What will you see?

The Serial Monitor (115200 baud) shows `Distance: .. cm`. As you move your hand closer to the sensor, the number gets smaller. If no echo comes back, it shows `-1`.

***

## 3. Functions Used

| Function | What does it do? |
| --- | --- |
| `begin()` | Prepares the sensor pins. |
| `getDistance()` | Gives the distance in centimeters (cm). If no echo comes back (the object is too far away or there is nothing there), it returns `-1`. |

***

## 4. Common Mistakes

| Symptom | Possible cause | Fix |
| --- | --- | --- |
| Compile error `E02` | The module needs a port with two digital signals | Use `DOOR3`, `DOOR4`, `DOOR6`, `DOOR7` or `DOOR8` |
| The module doesn't work | The cable is in the wrong port, or the port in the code is different | Compare the cable with the `DOORn` in the code |

***

## Next Step

To explore the other modules, see the [Using the Modules](led.md) section. To see which module goes into which port, see the [Board Map](../basics/board-map.md) page.

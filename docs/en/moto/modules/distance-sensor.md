---
icon: material/ruler
---

# What Is the Ultrasonic Distance Sensor? How Do You Use It?

The ultrasonic distance sensor (HC-SR04) sends out a high-pitched sound that human ears can't hear, and measures how long it takes for the sound to hit an object and come back. From this time, it works out the distance to the object in centimeters. It is used in robots that avoid obstacles, and in projects like parking sensors and level measuring.

!!! info "Info"

    **Ports it can be plugged into:** Port 1, Port 2 (digital, two signals). You can see the map of the ports on the [Pinoo Moto Board Map](../basics/board-map.md) page.

![The ultrasonic distance sensor highlighted in the Pinoo module chart](../assets/moto-modul-ultrasonik-mesafe-sensoru.jpg)

***

## 1. Connection and Pins

This module must be connected to a port on the Pinoo Moto that has the right features.

| Board Model    | Ports You Can Use |
| -------------- | ----------------- |
| **Pinoo Moto** | Port 1, Port 2    |

!!! warning "Watch out"

    The ultrasonic sensor uses two digital pins: **TRIG** (sends the sound, pin2 of the port) and **ECHO** (listens for the echo, pin4 of the port). That's why it only goes into **Port 1** or **Port 2**. Port 3 is analog only, and Port 4 is the I2C line. When it's plugged into Port 1, the LED on the board blinks very fast. This is normal: the TRIG pin (D13) is the same pin as the built-in LED.

### Connection Diagram

```mermaid
graph LR
    PinooCard["Pinoo Moto Board"] -->|"Port 1 or Port 2 (Purple-Green)"| RJ11_Kablo["RJ11 Connection Cable"]
    RJ11_Kablo --> Modul["Ultrasonic Distance Sensor"]
```

***

## 2. Using It with the Pinoo SDK (Arduino C++)

The code below is an example for this module written with the **Pinoo SDK**. In the example, the module is connected to **Port 1**. You can also open it in the Arduino IDE from **File > Examples > Pinoo Modules > Pinoo\_Moto > DistanceSensor**.

```cpp
/**
 * @file DistanceSensor.ino
 * @brief Bilingual (TR/EN) example for Pinoo Distance Sensor module.
 * 
 * Bu örnek Door 1'e bağlı HC-SR04 Mesafe Sensörü modülünün kullanımını gösterir.
 * This example demonstrates usage of HC-SR04 Distance Sensor module connected to Door 1.
 */

#include <Pinoo.h>

// Distance Sensor connected to Door 1 (Dual Signal)
Pinoo_DistanceSensor distanceSensor(DOOR1);

void setup() {
  Serial.begin(9600);
  distanceSensor.begin(); // Initialize the sensor
}

void loop() {
  // Measure the distance in cm
  float distance = distanceSensor.getDistance();

  // Print the value to the Serial Monitor
  Serial.print("Distance: ");
  if (distance >= 0) {
    Serial.print(distance);
    Serial.println(" cm");
  } else {
    Serial.println("Out of Range");
  }

  delay(200);
}
```

### What will you see?

The Serial Monitor shows `Distance: .. cm`. The closer you bring your hand to the sensor, the smaller the value gets. If no object is detected, it shows `Out of Range`.

***

## 3. Functions Used

| Function        | What does it do?                                                                                                      |
| --------------- | --------------------------------------------------------------------------------------------------------------------- |
| `begin()`       | Gets the sensor pins ready.                                                                                           |
| `getDistance()` | Gives the distance in centimeters (cm). If no echo comes back (the object is too far away or not there), it returns `-1`. |

***

## 4. Common Mistakes

| Symptom                 | Possible cause                                                    | Fix                                                     |
| ----------------------- | ----------------------------------------------------------------- | ------------------------------------------------------- |
| Compile error `E02`     | The module needs a digital port with two signals                  | Use `DOOR1` or `DOOR2`                                  |
| The module doesn't work | The cable is in the wrong port, or the code uses a different port | Compare the cable with the `DOORn` written in your code |

For more fixes, see the [Troubleshooting](../troubleshooting.md) page.

***

## Next Step

To explore other modules, go to the [Using the Modules](led.md) section. To see which module goes into which port, see the [Board Map](../basics/board-map.md) page.

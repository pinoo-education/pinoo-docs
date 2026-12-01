---
icon: material/water
---

# What Is the Water Level Sensor? How Do You Use It?

The Water Level Sensor is an analog input sensor. It has parallel copper lines on it, and it measures how their resistance changes when they touch water. It is used to detect how high the water is in rain alarm projects, water tank level checks, or smart farming watering systems.

!!! info "Info"

    **Ports it can be plugged into:** Port 5, 6, 7, 8, 9 (analog). You can see the map of the ports on the [Pinoo ESP32 Board Map](../basics/board-map.md) page.

![Water Level Sensor, highlighted on the Pinoo module chart](../assets/modul-su-seviye-sensoru.jpg)

***

## 1. Connection and Pins

This module must be connected to a port on the Pinoo ESP32 that has the right features.

| Board Model | Ports You Can Use |
| --- | --- |
| **Pinoo ESP32** | Port 5, 6, 7, 8, 9 |

!!! warning "Watch out"

    When Wi-Fi is on, **Port 6 and Port 7** can't do analog readings (these ports are connected to ADC2, which Wi-Fi also uses). In projects that connect to the internet, plug this module into **Port 5, 8 or 9**.

### Connection Diagram

```mermaid
graph LR
    PinooCard["Pinoo ESP32 Board"] -->|"Analog port (5, 6, 7, 8, 9)"| RJ11_Kablo["RJ11 Connection Cable"]
    RJ11_Kablo --> Modul["Water Level Sensor"]
```

***

## 2. Using It with the Pinoo SDK (Arduino C++)

The code below is an example for this module made with the **Pinoo SDK**. In the example, the module is connected to **Port 8**. You can also open it in the Arduino IDE from **File > Examples > Pinoo Modules > Pinoo\_ESP32 > WaterSensor**.

```cpp
/**
 * @file WaterSensor.ino
 * @brief Pinoo ESP32 Shield — Water Level Sensor usage example.
 *
 * This example shows how to read the water level (%) as an analog value
 * from the Water Level sensor connected to Port 8.
 *
 * NOTE: Port 8 (D32/D33) supports analog reading (ADC). The ESP32's 12-bit ADC
 * value is automatically scaled by the SDK to the 10-bit (0-1023) range.
 *
 * Bilingual (TR/EN) Water Level Sensor example for Pinoo ESP32 Shield.
 */

#include <Pinoo.h>

#if !defined(ARDUINO_ARCH_ESP32)
  #error "This example is only for Pinoo ESP32 Shield."
#endif

// Water Level Sensor on Port 8 (D32)
Pinoo_WaterSensor suSensoru(DOOR8);

void setup() {
  Serial.begin(115200);
  suSensoru.begin(); // Initialize sensor
}

void loop() {
  // Read the raw analog value
  // and turn it into a level percentage
  int hamDeger = suSensoru.readValue();
  int yuzde = map(hamDeger, 0, 1023, 0, 100);

  Serial.print("Raw: ");
  Serial.print(hamDeger);
  Serial.print(" | Water Level: ");
  Serial.print(yuzde);
  Serial.println("%");

  delay(300);
}
```

### What will you see?

In the Serial Monitor (115200 baud), you'll see the raw value and the water level (as a percentage). The value changes as you dip the sensor into water.

***

## 3. Functions Used

| Function | What does it do? |
| --- | --- |
| `begin()` | Prepares the sensor pin. |
| `readValue()` | Gives the raw analog value. The value changes as more of the sensor is dipped into water. |

***

## 4. Common Mistakes

| Symptom | Possible cause | Solution |
| --- | --- | --- |
| Compile error `E01` | The module was set to a port that isn't analog | Use `DOOR5`, `DOOR8` or `DOOR9` |
| The module doesn't work | The cable is in the wrong port, or the port in the code is different | Compare the cable with the `DOORn` in your code |

***

## Next Step

To explore other modules, go to the [Using the Modules](led.md) section. To see which module goes into which port, check the [Board Map](../basics/board-map.md) page.

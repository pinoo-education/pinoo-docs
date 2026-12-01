---
icon: material/sprout
---

# What Is the Soil Moisture Sensor? How Do You Use It?

The Soil Moisture Sensor is an analog input sensor used to measure the amount of water in the soil (its moisture level). The sensor's two probes measure the resistance of the water in the soil. It is widely used in smart watering systems, flower pot monitoring projects and farm automation.

!!! info "Info"

    **Ports it can be plugged into:** Port 3, Port 4 (analog). You can see the map of the ports on the [Pinoo Moto Board Map](../basics/board-map.md) page.

![The soil moisture sensor highlighted in the Pinoo module chart](../assets/moto-modul-toprak-nem-sensoru.jpg)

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
    RJ11_Kablo --> Modul["Soil Moisture Sensor"]
```

***

## 2. Using It with the Pinoo SDK (Arduino C++)

The code below is an example for this module written with the **Pinoo SDK**. In the example, the module is connected to **Port 3**. You can also open it in the Arduino IDE from **File > Examples > Pinoo Modules > Pinoo\_Moto > SoilMoisture**.

```cpp
/**
 * @file SoilMoisture.ino
 * @brief Bilingual (TR/EN) example for Pinoo Soil Moisture Sensor module.
 * 
 * Bu örnek Door 3'e bağlı Toprak Nem Sensörü modülünün kullanımını gösterir.
 * This example demonstrates usage of Soil Moisture Sensor module connected to Door 3.
 */

#include <Pinoo.h>

// Soil Moisture Sensor connected to Door 3 (Analog)
Pinoo_SoilMoisture soilSensor(DOOR3);

void setup() {
  Serial.begin(9600);
  soilSensor.begin(); // Initialize the sensor
}

void loop() {
  // Read the raw and percentage moisture levels
  int raw = soilSensor.readValue();
  int percent = soilSensor.getMoisturePercentage();

  // Print the values to the Serial Monitor
  Serial.print("Moisture: ");
  Serial.print(raw);
  Serial.print(" (");
  Serial.print(percent);
  Serial.println("%)");

  delay(500);
}
```

### What will you see?

Every half second, the Serial Monitor shows `Moisture: raw value (percent%)`. When you push the probes into wet soil, the value changes.

***

## 3. Functions Used

| Function                  | What does it do?                        |
| ------------------------- | --------------------------------------- |
| `begin()`                 | Gets the sensor pin ready.              |
| `readValue()`             | Gives the raw analog value.             |
| `getMoisturePercentage()` | Gives the moisture as a percentage (%). |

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

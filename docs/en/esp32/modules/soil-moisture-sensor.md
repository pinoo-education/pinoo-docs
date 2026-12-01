---
icon: material/sprout
---

# What Is the Soil Moisture Sensor? How Do You Use It?

The Soil Moisture Sensor is an analog input sensor used to measure the amount of water in the soil (its moisture level). The sensor's two probes measure the resistance of the water in the soil. It's widely used in smart watering systems, flower pot monitoring projects and farm automation.

!!! info "Info"

    **Ports you can plug it into:** Port 5, 6, 7, 8, 9 (analog). You can see the map of the ports on the [Pinoo ESP32 Board Map](../basics/board-map.md) page.

![Soil Moisture Sensor, highlighted on the Pinoo module chart](../assets/modul-toprak-nem-sensoru.jpg)

***

## 1. Connection and Pins

This module must be connected to a port on the Pinoo ESP32 that has the right features (in code, a port is called a DOOR).

| Board Model | Usable Ports (Doors) |
| --- | --- |
| **Pinoo ESP32** | Port 5, 6, 7, 8, 9 |

!!! warning "Watch out"

    When Wi-Fi is on, **Port 6 and Port 7** can't read analog values (these ports are connected to ADC2, which Wi-Fi also uses). For projects connected to the internet, plug this module into **Port 5, 8 or 9**.

### Connection Diagram

```mermaid
graph LR
    PinooCard["Pinoo ESP32 board"] -->|"Analog port (5, 6, 7, 8, 9)"| RJ11_Kablo["RJ11 connection cable"]
    RJ11_Kablo --> Modul["Soil Moisture Sensor"]
```

***

## 2. Using It with the Pinoo SDK (Arduino C++)

The code below is an example for this module written with the **Pinoo SDK**. In the example, the module is connected to **Port 9**. You can also open it in Arduino IDE from **File > Examples > Pinoo Modules > Pinoo\_ESP32 > SoilMoisture**.

```cpp
/**
 * @file SoilMoisture.ino
 * @brief Pinoo ESP32 Shield — Toprak Nem Sensörü kullanım örneği.
 *
 * Bu örnek Port 9'a bağlı Toprak Nem (Soil Moisture) sensöründen 
 * toprağın nem oranını (%) okumayı gösterir.
 *
 * UYARI: Port 9 (D34) input-only analog bir pindir ve yalnızca sensör okumaları için
 * kullanılabilir. ESP32'nin 12-bit ADC değeri otomatik olarak 10-bit (0-1023)
 * aralığına ölçeklenir.
 *
 * Bilingual (TR/EN) Soil Moisture Sensor example for Pinoo ESP32 Shield.
 */

#include <Pinoo.h>

#if !defined(ARDUINO_ARCH_ESP32)
  #error "This example is only for Pinoo ESP32 Shield."
#endif

// Soil Moisture sensor on Port 9 (D34, input-only analog)
Pinoo_SoilMoisture nemSensoru(DOOR9);

void setup() {
  Serial.begin(115200);
  nemSensoru.begin(); // Start the sensor
}

void loop() {
  // Read the raw analog value and the moisture percentage
  // (0-100%)
  int hamDeger = nemSensoru.readValue();
  int yuzde = nemSensoru.getMoisturePercentage();

  Serial.print("Raw: ");
  Serial.print(hamDeger);
  Serial.print(" | Soil Moisture: ");
  Serial.print(yuzde);
  Serial.println("%");

  delay(500);
}
```

### What will you see?

The Serial Monitor (115200 baud) shows the raw value and the soil moisture (as a percentage). When you push the probe into wet soil, the value changes.

***

## 3. Functions Used

| Function | What does it do? |
| --- | --- |
| `begin()` | Prepares the sensor pin. |
| `readValue()` | Gives the raw analog value. |
| `getMoisturePercentage()` | Gives the moisture as a percentage (%). |

***

## 4. Common Mistakes

| Symptom | Possible cause | Fix |
| --- | --- | --- |
| Compile error `E01` | The module was set to a port that isn't analog | Use `DOOR5`, `DOOR8` or `DOOR9` |
| The module doesn't work | The cable is in the wrong port, or the port in the code is different | Compare the cable with the `DOORn` in the code |

***

## Next Step

To explore the other modules, see the [Using the Modules](led.md) section. To see which module goes into which port, see the [Board Map](../basics/board-map.md) page.

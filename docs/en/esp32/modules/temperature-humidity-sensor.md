---
icon: material/thermometer
---

# What Is the Temperature-Humidity Sensor? How Do You Use It?

The temperature-humidity sensor (DHT11) is a digital input module that measures the temperature (°C) and the relative humidity (%) of the air around it. With one module, you get two different pieces of information. It's used in projects like weather stations, smart greenhouses and room climate monitoring.

!!! info "Info"

    **Ports you can plug it into:** Port 1, 2, 3, 4, 6, 7, 8 (digital). You can see the map of the ports on the [Pinoo ESP32 Board Map](../basics/board-map.md) page.

![Temperature-Humidity Sensor, highlighted on the Pinoo module chart](../assets/modul-sicaklik-nem-sensoru.jpg)

***

## 1. Connection and Pins

This module must be connected to a port on the Pinoo ESP32 that has the right features (in code, a port is called a DOOR).

| Board Model | Usable Ports (Doors) |
| --- | --- |
| **Pinoo ESP32** | Port 1, 2, 3, 4, 6, 7, 8 |

!!! warning "Watch out"

    Port 5 and Port 9 are input-only ports, which means they can't send a signal to a module. Port 10 is the I2C line. This module doesn't go into those ports.

### Connection Diagram

```mermaid
graph LR
    PinooCard["Pinoo ESP32 board"] -->|"Digital port (1-4 or 6-8)"| RJ11_Kablo["RJ11 connection cable"]
    RJ11_Kablo --> Modul["Temperature-Humidity Sensor"]
```

***

## 2. Using It with the Pinoo SDK (Arduino C++)

The code below is an example for this module written with the **Pinoo SDK**. In the example, the module is connected to **Port 3**. You can also open it in Arduino IDE from **File > Examples > Pinoo Modules > Pinoo\_ESP32 > TempHumidity**.

```cpp
/**
 * @file TempHumidity.ino
 * @brief Pinoo ESP32 Shield — Sıcaklık ve Nem (DHT) Sensörü örneği.
 *
 * Bu örnek Port 3'e bağlı olan Sıcaklık ve Nem (DHT11/DHT22) sensöründen 
 * ortamın sıcaklık (°C) ve nem (%) değerlerini okumayı gösterir.
 *
 * UYARI: DHT sensörleri donanımsal çift yönlü dijital haberleşme yapar.
 * Port 3 (D18/D19) bu işlem için uygundur.
 *
 * Bilingual (TR/EN) DHT Temp/Humidity Sensor example for Pinoo ESP32 Shield.
 */

#include <Pinoo.h>

#if !defined(ARDUINO_ARCH_ESP32)
  #error "This example is only for Pinoo ESP32 Shield."
#endif

// Temperature-humidity sensor on Port 3 (D18)
Pinoo_TempHumidity dht(DOOR3);

void setup() {
  Serial.begin(115200);
  dht.begin(); // Start the sensor
}

void loop() {
  // Read the sensor values
  if (dht.read()) {
    float sicaklik = dht.getTemperature();
    float nem = dht.getHumidity();

    Serial.print("Temperature: ");
    Serial.print(sicaklik);
    Serial.print(" *C | Humidity: ");
    Serial.print(nem);
    Serial.println(" %");
  } else {
    Serial.println("DHT reading failed!");
  }

  delay(2000);
}
```

### What will you see?

Every two seconds, the Serial Monitor (115200 baud) shows the temperature (°C) and the humidity (%). If a measurement fails, you'll see `DHT reading failed!`.

***

## 3. Functions Used

| Function | What does it do? |
| --- | --- |
| `begin()` | Prepares the sensor. |
| `read()` | Takes a measurement. Returns `true` if it worked. |
| `getTemperature()` | Gives the temperature (°C) from the last measurement. |
| `getHumidity()` | Gives the humidity (%) from the last measurement. |

***

## 4. Common Mistakes

| Symptom | Possible cause | Fix |
| --- | --- | --- |
| Compile error `E13` | The module was set to a port that isn't digital (Port 5, 9 or 10) | Use `DOOR1`, `DOOR2`, `DOOR3`, `DOOR4`, `DOOR6`, `DOOR7` or `DOOR8` |
| The module doesn't work | The cable is in the wrong port, or the port in the code is different | Compare the cable with the `DOORn` in the code |
| It shows `DHT reading failed!` | The sensor connection is loose, or measurements are taken too often | Check the cable and wait at least 2 seconds between measurements |

***

## Next Step

To explore the other modules, see the [Using the Modules](led.md) section. To see which module goes into which port, see the [Board Map](../basics/board-map.md) page.

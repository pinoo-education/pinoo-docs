---
icon: material/thermometer
---

# What Is the Temperature-Humidity Sensor? How Do You Use It?

The temperature-humidity sensor (DHT11) is a digital input module that measures the temperature (°C) and the relative humidity (%) of the air around it. You get two different pieces of information from one module. It is used in projects like weather stations, smart greenhouses and room climate monitoring.

!!! info "Info"

    **Ports it can be plugged into:** Port 1, Port 2 (digital). You can see the map of the ports on the [Pinoo Moto Board Map](../basics/board-map.md) page.

![The temperature-humidity sensor highlighted in the Pinoo module chart](../assets/moto-modul-sicaklik-nem-sensoru.jpg)

***

## 1. Connection and Pins

This module must be connected to a port on the Pinoo Moto that has the right features.

| Board Model    | Ports You Can Use |
| -------------- | ----------------- |
| **Pinoo Moto** | Port 1, Port 2    |

!!! warning "Watch out"

    The DHT11 sensor can give at most one reading every two seconds. That's why the code uses `delay(2000)`.

### Connection Diagram

```mermaid
graph LR
    PinooCard["Pinoo Moto Board"] -->|"Port 1 or Port 2 (Purple-Green)"| RJ11_Kablo["RJ11 Connection Cable"]
    RJ11_Kablo --> Modul["Temperature and Humidity Sensor"]
```

***

## 2. Using It with the Pinoo SDK (Arduino C++)

The code below is an example for this module written with the **Pinoo SDK**. In the example, the module is connected to **Port 1**. You can also open it in the Arduino IDE from **File > Examples > Pinoo Modules > Pinoo\_Moto > TempHumidity**.

```cpp
/**
 * @file TempHumidity.ino
 * @brief Bilingual (TR/EN) example for Pinoo Temperature & Humidity Sensor.
 * 
 * Bu örnek Door 1'e bağlı Sıcaklık-Nem (DHT11) Sensörü modülünün kullanımını gösterir.
 * This example demonstrates usage of Temp-Humidity (DHT11) Sensor module connected to Door 1.
 */

#include <Pinoo.h>

// DHT11 connected to Door 1 (Digital)
Pinoo_TempHumidity dht(DOOR1);

void setup() {
  Serial.begin(9600);
  dht.begin(); // Initialize the sensor
}

void loop() {
  // Take a reading
  if (dht.read()) {
    float temp = dht.getTemperature();
    float hum = dht.getHumidity();

    Serial.print("Temp: ");
    Serial.print(temp);
    Serial.print(" *C | Humidity: ");
    Serial.print(hum);
    Serial.println("%");
  } else {
    Serial.println("Sensor read failed");
  }

  delay(2000); // Wait at least 2 seconds
}
```

### What will you see?

Every two seconds, the Serial Monitor shows `Temp: .. *C | Humidity: ..%`. If a reading fails, you'll see `Sensor read failed`.

***

## 3. Functions Used

| Function           | What does it do?                                    |
| ------------------ | --------------------------------------------------- |
| `begin()`          | Gets the sensor ready.                              |
| `read()`           | Takes a reading. Returns `true` if it worked.       |
| `getTemperature()` | Gives the temperature (°C) from the last reading.   |
| `getHumidity()`    | Gives the humidity (%) from the last reading.       |

***

## 4. Common Mistakes

| Symptom                          | Possible cause                                                     | Fix                                                          |
| -------------------------------- | ------------------------------------------------------------------ | ------------------------------------------------------------ |
| Compile error `E13`              | The module was set to a port that is not digital                   | Use `DOOR1` or `DOOR2`                                       |
| The module doesn't work          | The cable is in the wrong port, or the code uses a different port  | Compare the cable with the `DOORn` written in your code      |
| It shows `Sensor read failed`    | The sensor connection is loose, or readings are taken too often    | Check the cable and wait at least 2 seconds between readings |

For more fixes, see the [Troubleshooting](../troubleshooting.md) page.

***

## Next Step

To explore other modules, go to the [Using the Modules](led.md) section. To see which module goes into which port, see the [Board Map](../basics/board-map.md) page.

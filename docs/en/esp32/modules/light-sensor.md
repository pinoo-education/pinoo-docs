---
icon: material/brightness-6
---

# What Is the Light Sensor? How Do You Use It?

The Light Sensor (LDR - Light Dependent Resistor) is an analog input sensor whose resistance changes with the amount of light falling on it (its lux value). This way it can tell whether the place around it is bright or dark. It's often used in smart street light projects, day-night detector circuits and solar panel systems that follow the light.

!!! info "Info"

    **Ports you can plug it into:** Port 5, 6, 7, 8, 9 (analog). You can see the map of the ports on the [Pinoo ESP32 Board Map](../basics/board-map.md) page.

![Light Sensor, highlighted on the Pinoo module chart](../assets/modul-isik-siddeti-sensoru.jpg)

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
    RJ11_Kablo --> Modul["Light Sensor"]
```

***

## 2. Using It with the Pinoo SDK (Arduino C++)

The code below is an example for this module written with the **Pinoo SDK**. In the example, the module is connected to **Port 5**. You can also open it in Arduino IDE from **File > Examples > Pinoo Modules > Pinoo\_ESP32 > Ldr**.

```cpp
/**
 * @file Ldr.ino
 * @brief Pinoo ESP32 Shield — LDR (Işık) Sensörü kullanım örneği.
 *
 * Bu örnek Port 5'e bağlı LDR modülünden ortamın ışık yoğunluğunu okumayı gösterir.
 *
 * UYARI: Port 5 (D36) input-only analog bir pindir ve yalnızca sensör okumaları için
 * kullanılabilir. ESP32'nin 12-bit ADC değeri otomatik olarak 10-bit (0-1023)
 * aralığına ölçeklenir.
 *
 * Bilingual (TR/EN) LDR (Light Sensor) example for Pinoo ESP32 Shield.
 */

#include <Pinoo.h>

#if !defined(ARDUINO_ARCH_ESP32)
  #error "This example is only for Pinoo ESP32 Shield."
#endif

// LDR sensor on Port 5 (D36, input-only analog)
Pinoo_Ldr ldr(DOOR5);

void setup() {
  Serial.begin(115200);
  ldr.begin(); // Start the LDR
}

void loop() {
  // Read the raw analog value and the light percentage
  // (0-100%)
  int hamDeger = ldr.readValue();
  int yuzde = ldr.getLightPercentage();

  Serial.print("Raw Value: ");
  Serial.print(hamDeger);
  Serial.print(" | Light %: ");
  Serial.print(yuzde);
  Serial.println("%");

  delay(300);
}
```

### What will you see?

The Serial Monitor (115200 baud) shows the raw value and the light percentage. When you cover the sensor with your hand, the value changes.

***

## 3. Functions Used

| Function | What does it do? |
| --- | --- |
| `begin()` | Prepares the sensor pin. |
| `readValue()` | Gives the raw analog value. |
| `getLightPercentage()` | Gives the light level as a percentage (%). |

***

## 4. Common Mistakes

| Symptom | Possible cause | Fix |
| --- | --- | --- |
| Compile error `E01` | The module was set to a port that isn't analog | Use `DOOR5`, `DOOR8` or `DOOR9` |
| The module doesn't work | The cable is in the wrong port, or the port in the code is different | Compare the cable with the `DOORn` in the code |

***

## Next Step

To explore the other modules, see the [Using the Modules](led.md) section. To see which module goes into which port, see the [Board Map](../basics/board-map.md) page.

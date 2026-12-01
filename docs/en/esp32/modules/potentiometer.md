---
icon: material/knob
---

# What Is a Potentiometer? How Do You Use It?

The potentiometer module is an adjustable resistor: you turn it by hand to change its resistance. It works by changing the voltage that reaches the board, and it is an analog input part. It's widely used as a control in robot arm joints, in radio-style volume or brightness knobs and in all kinds of games.

!!! info "Info"

    **Ports you can plug it into:** Port 5, 6, 7, 8, 9 (analog). You can see the map of the ports on the [Pinoo ESP32 Board Map](../basics/board-map.md) page.

![Potentiometer, highlighted on the Pinoo module chart](../assets/modul-potansiyometre.jpg)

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
    RJ11_Kablo --> Modul["Potentiometer"]
```

***

## 2. Using It with the Pinoo SDK (Arduino C++)

The code below is an example for this module written with the **Pinoo SDK**. In the example, the module is connected to **Port 5**. You can also open it in Arduino IDE from **File > Examples > Pinoo Modules > Pinoo\_ESP32 > Potentiometer**.

```cpp
/**
 * @file Potentiometer.ino
 * @brief Pinoo ESP32 Shield — Potansiyometre modülü kullanım örneği.
 *
 * Bu örnek Port 5'e bağlı olan Potansiyometre modülünün analog değerini
 * okumayı gösterir.
 *
 * UYARI: Port 5 (D36) input-only analog pindir. Donanımsal 12-bit ADC çözünürlüğü,
 * SDK tarafından otomatik olarak 10-bit (0-1023) aralığına ölçeklenir.
 *
 * Bilingual (TR/EN) Potentiometer example for Pinoo ESP32 Shield.
 */

#include <Pinoo.h>

#if !defined(ARDUINO_ARCH_ESP32)
  #error "This example is only for Pinoo ESP32 Shield."
#endif

// Potentiometer on Port 5 (D36, input-only analog)
Pinoo_Potentiometer pot(DOOR5);

void setup() {
  Serial.begin(115200);
  pot.begin(); // Start the potentiometer
}

void loop() {
  // Read the raw analog value and the position percentage
  // (0-100%)
  int hamDeger = pot.readValue();
  int yuzde = pot.getValuePercentage();

  Serial.print("Raw: ");
  Serial.print(hamDeger);
  Serial.print(" | Position %: ");
  Serial.print(yuzde);
  Serial.println("%");

  delay(200);
}
```

### What will you see?

The Serial Monitor (115200 baud) shows the raw value and the position of the knob (as a percentage). As you turn the knob, the value changes.

***

## 3. Functions Used

| Function | What does it do? |
| --- | --- |
| `begin()` | Prepares the pot pin. |
| `readValue()` | Gives the raw analog value. |
| `getValuePercentage()` | Gives the position of the knob as a percentage (%). |

***

## 4. Common Mistakes

| Symptom | Possible cause | Fix |
| --- | --- | --- |
| Compile error `E01` | The module was set to a port that isn't analog | Use `DOOR5`, `DOOR8` or `DOOR9` |
| The module doesn't work | The cable is in the wrong port, or the port in the code is different | Compare the cable with the `DOORn` in the code |

***

## Next Step

To explore the other modules, see the [Using the Modules](led.md) section. To see which module goes into which port, see the [Board Map](../basics/board-map.md) page.

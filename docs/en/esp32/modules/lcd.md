---
icon: material/monitor
---

# What Is the LCD Screen? How Do You Use It?

The I2C 1602 LCD Screen module is a display we use in our projects to show data as characters on a screen (sensor values, status messages, counters and so on). It has a display area of 2 rows with 16 characters each (16x2).

!!! info "Info"

    **Ports you can plug it into:** Port 10 (I2C). You can see the map of the ports on the [Pinoo ESP32 Board Map](../basics/board-map.md) page.

![LCD Screen, highlighted on the Pinoo module chart](../assets/modul-lcd-ekran.jpg)

***

## 1. Connection and Pins

This module must be connected to a port on the Pinoo ESP32 that has the right features (in code, a port is called a DOOR).

| Board Model | Usable Ports (Doors) |
| --- | --- |
| **Pinoo ESP32** | Port 10 |

!!! warning "Watch out"

    The LCD screen uses the I2C line and only goes into **Port 10**. The screen's default address is 0x27. If the address is different, write `Pinoo_Lcd lcd(DOOR10, address);`.

### Connection Diagram

```mermaid
graph LR
    PinooCard["Pinoo ESP32 board"] -->|"Port 10 (I2C)"| RJ11_Kablo["RJ11 connection cable"]
    RJ11_Kablo --> Modul["LCD Screen"]
```

***

## 2. Using It with the Pinoo SDK (Arduino C++)

The code below is an example for this module written with the **Pinoo SDK**. In the example, the module is connected to **Port 10**. You can also open it in Arduino IDE from **File > Examples > Pinoo Modules > Pinoo\_ESP32 > Lcd**.

```cpp
/**
 * @file Lcd.ino
 * @brief Pinoo ESP32 Shield — I2C LCD Ekran kullanım örneği.
 *
 * Bu örnek Port 10 (donanımsal I2C portu) üzerine bağlı I2C LCD ekranın 
 * kullanımını gösterir.
 *
 * I2C Pin Mimarisi / I2C Pin Layout:
 *   SDA → D21
 *   SCL → D22
 *
 * Bilingual (TR/EN) I2C LCD Screen example for Pinoo ESP32 Shield.
 */

#include <Pinoo.h>

#if !defined(ARDUINO_ARCH_ESP32)
  #error "This example is only for Pinoo ESP32 Shield."
#endif

// I2C LCD screen on Port 10
// (the I2C address is usually 0x27 or 0x3F)
Pinoo_Lcd lcd(DOOR10);

void setup() {
  lcd.begin(); // Start the LCD
  
  lcd.print("Pinoo ESP32!"); // Write on the first row
  lcd.setCursor(0, 1);
  lcd.print("I2C LCD Ready"); // Write on the second row
  delay(2000);
}

void loop() {
  // Write a counter of the seconds that have passed
  // on the second row of the screen
  lcd.setCursor(0, 1);
  lcd.print("                ");  // Clear row 2
  lcd.setCursor(0, 1);
  lcd.print("Seconds: ");
  lcd.print(millis() / 1000);
  delay(500);
}
```

### What will you see?

The first row of the screen shows `Pinoo ESP32!` and the second row shows `I2C LCD Ready`. Two seconds later, the second row starts counting the seconds since the board was turned on.

***

## 3. Functions Used

| Function | What does it do? |
| --- | --- |
| `begin()` | Starts the screen. |
| `backlight() / noBacklight()` | Turns the backlight on / off. |
| `clear()` | Clears the screen. |
| `home()` | Moves the cursor to the top left corner. |
| `setCursor(column, row)` | Moves the cursor to the given position (column 0-15, row 0-1). |
| `print(text) / print(number)` | Writes text or a number on the screen. |

***

## 4. Common Mistakes

| Symptom | Possible cause | Fix |
| --- | --- | --- |
| Compile error `E03` | The LCD screen wasn't set to the I2C port | Use `DOOR10` |
| The module doesn't work | The cable is in the wrong port, or the port in the code is different | Compare the cable with the `DOORn` in the code |
| The screen is blank or only shows boxes | The backlight is off, or the I2C address is different | Add `lcd.backlight();` inside `setup()`. If the address isn't 0x27, write `Pinoo_Lcd lcd(DOOR10, address)` |

***

## Next Step

To explore the other modules, see the [Using the Modules](led.md) section. To see which module goes into which port, see the [Board Map](../basics/board-map.md) page.

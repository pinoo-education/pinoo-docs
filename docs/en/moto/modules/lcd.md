---
icon: material/monitor
---

# What Is the LCD Screen? How Do You Use It?

The I2C 1602 LCD Screen module is a visual output unit that we use in our projects to show data (sensor values, status messages, counters and so on) as characters on a screen. It has room for 2 lines with 16 characters on each line (16x2).

!!! info "Info"

    **Ports it can be plugged into:** Port 4 (I2C). You can see the map of the ports on the [Pinoo Moto Board Map](../basics/board-map.md) page.

![The LCD screen highlighted in the Pinoo module chart](../assets/moto-modul-lcd-ekran.jpg)

***

## 1. Connection and Pins

This module must be connected to a port on the Pinoo Moto that has the right features.

| Board Model    | Ports You Can Use |
| -------------- | ----------------- |
| **Pinoo Moto** | Port 4            |

!!! warning "Watch out"

    The LCD screen uses the I2C line. The Pinoo Moto's motor driver uses the same line too (the driver address is 0x40, the LCD's default address is 0x27), so both can work at the same time. In a test on the Pinoo Moto, the LCD kept working fine while the motors were running. If your screen has a different address, write `Pinoo_Lcd lcd(DOOR4, address);`.

### Connection Diagram

```mermaid
graph LR
    PinooCard["Pinoo Moto Board"] -->|"Port 4 (Red-White)"| RJ11_Kablo["RJ11 Connection Cable"]
    RJ11_Kablo --> Modul["LCD Screen Module"]
```

***

## 2. Using It with the Pinoo SDK (Arduino C++)

The code below is an example for this module written with the **Pinoo SDK**. In the example, the module is connected to **Port 4**. You can also open it in the Arduino IDE from **File > Examples > Pinoo Modules > Pinoo\_Moto > Lcd**.

```cpp
/**
 * @file Lcd.ino
 * @brief Bilingual (TR/EN) example for Pinoo LCD Screen module.
 * 
 * Bu örnek Door 4'e bağlı I2C LCD Ekran modülünün kullanımını gösterir.
 * This example demonstrates usage of I2C LCD Screen module connected to Door 4.
 */

#include <Pinoo.h>

// I2C LCD screen connected to Door 4 (Hardware I2C)
Pinoo_Lcd lcd(DOOR4);

void setup() {
  lcd.begin(); // Initialize the LCD
  
  // Turn on the backlight
  lcd.backlight();

  // Clear the screen
  lcd.clear();

  // Print text
  lcd.print("Pinoo Robotics!");
  
  // Move the cursor to the 2nd row (Column 0, Row 1)
  lcd.setCursor(0, 1);
  lcd.print("I2C LCD Screen");
}

void loop() {
  // Nothing to repeat in the loop
}
```

### What will you see?

The first line of the screen shows `Pinoo Robotics!` and the second line shows `I2C LCD Screen`.

***

## 3. Functions Used

| Function                      | What does it do?                                               |
| ----------------------------- | -------------------------------------------------------------- |
| `begin()`                     | Starts the screen.                                             |
| `backlight() / noBacklight()` | Turns the backlight on / off.                                  |
| `clear()`                     | Clears the screen.                                             |
| `home()`                      | Moves the cursor to the top left corner.                       |
| `setCursor(column, row)`      | Moves the cursor to the given position (column 0-15, row 0-1). |
| `print(text) / print(number)` | Writes text or a number on the screen.                         |

***

## 4. Common Mistakes

| Symptom                                 | Possible cause                                                    | Fix                                                                                                                 |
| --------------------------------------- | ----------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------- |
| Compile error `E03`                     | The LCD screen was not set to the I2C port                        | Use `DOOR4`                                                                                                         |
| The module doesn't work                 | The cable is in the wrong port, or the code uses a different port | Compare the cable with the `DOORn` written in your code                                                             |
| The screen is blank or only shows boxes | `backlight()` was not called, or the I2C address is different     | Add the line `lcd.backlight()` inside `setup()`. If the address is not 0x27, write `Pinoo_Lcd lcd(DOOR4, address)` |

For more fixes, see the [Troubleshooting](../troubleshooting.md) page.

***

## Next Step

To explore other modules, go to the [Using the Modules](led.md) section. To see which module goes into which port, see the [Board Map](../basics/board-map.md) page.

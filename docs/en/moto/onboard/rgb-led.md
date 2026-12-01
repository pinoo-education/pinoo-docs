---
icon: material/palette
---

# What Is the RGB LED & How Do You Use It?

The Pinoo Moto has **2 built-in RGB LEDs** that you can use for color and light without any extra connection. You can set the color of each LED separately.

***

## 1. Hardware and Pins

This component is wired directly into the hardware of the Pinoo Moto board. That's why you don't need an external RJ11 connection.

| Feature                     | Description / Location                  |
| --------------------------- | --------------------------------------- |
| **Pinoo Moto Connection**   | Built-in (On the Board)                 |
| **Pin**                     | D9 (`PINOO_INTERNAL_RGB`)               |
| **Type**                    | 2 RGB LEDs (NeoPixel), on a single line |

On the right edge of the board, the two white LEDs marked **RGB1** and **RGB2** are the built-in RGB LEDs. In code, LED 0 is RGB1 and LED 1 is RGB2:

![The built-in RGB LEDs highlighted on the Pinoo Moto board](../assets/moto-kart-dahili-rgb-led.jpg)

### Data Flow Diagram

```mermaid
graph LR
    PinooCard["Pinoo Moto (Built-in)"] -->|"Built-in (Pin 9)"| Modul["Built-in RGB LED"]
```

***

## 2. Using It with the Pinoo SDK (Arduino C++)

The code below is a control program that shows the basic use of this component with the **Pinoo SDK**.

```cpp
/**
 * @file RgbLed.ino
 * @brief Pinoo RGB LED (NeoPixel) modülü kullanımı.
 * 
 * Bu örnek Pinoo Moto kartındaki dahili RGB LED'lerin (D9 pinine bağlı 2 adet)
 * ve harici RGB LED modüllerinin nasıl kontrol edileceğini gösterir.
 * 
 * This example demonstrates how to control the on-board RGB LEDs (2 LEDs on Pin D9)
 * and external RGB LED modules on the Pinoo Moto board.
 */

#include <Pinoo.h>

// Initialize the on-board RGB LEDs (Pin D9 and 2 LEDs by default)
Pinoo_RgbLed dahiliRgb(PINOO_INTERNAL_RGB, 2);

// Note: If you use an external RGB LED strip, you can give the port and the number of LEDs:
// Pinoo_RgbLed hariciRgb(DOOR1, 4); // RGB module with 4 LEDs connected to Door 1

void setup() {
  Serial.begin(9600);
  
  // Initialize the RGB LEDs
  dahiliRgb.begin();
  
  // Set the brightness (0 - 255)
  dahiliRgb.setBrightness(50); 
  
  Serial.println("Pinoo RGB LED Ready");
}

void loop() {
  // Step 1: Set the on-board LEDs to different colors (Pixel 0: Red, Pixel 1: Green)
  Serial.println("Red and Green");
  dahiliRgb.setColor(0, 255, 0, 0);   // LED 0 red
  dahiliRgb.setColor(1, 0, 255, 0);   // LED 1 green
  delay(1000);

  // Step 2: Change the colors (Pixel 0: Blue, Pixel 1: Yellow)
  Serial.println("Blue and Yellow");
  dahiliRgb.setColor(0, 0, 0, 255);   // LED 0 blue
  dahiliRgb.setColor(1, 255, 255, 0); // LED 1 yellow
  delay(1000);

  // Step 3: Set all LEDs to cyan at the same time
  Serial.println("Cyan (All)");
  dahiliRgb.setColorAll(0, 255, 255); // All LEDs cyan
  delay(1000);

  // Step 4: Turn off all LEDs
  Serial.println("Clear");
  dahiliRgb.clear();
  delay(1000);
}
```

---
icon: material/volume-high
---

# What Is the Built-in Buzzer & How Do You Use It?

With the built-in buzzer on the Pinoo Moto, you can play sounds and melodies without any extra connection.

***

## 1. Hardware and Pins

This component is wired directly into the hardware of the Pinoo Moto board. That's why you don't need an external RJ11 connection.

| Feature                     | Description / Location        |
| --------------------------- | ----------------------------- |
| **Pinoo Moto Connection**   | Built-in (On the Board)       |
| **Pin**                     | D8 (`PINOO_INTERNAL_BUZZER`)  |
| **Type**                    | Passive buzzer                |

On the right edge of the board, between **RGB1** and **RGB2**, the black part with **BUZZER** written on it is the built-in buzzer:

![The built-in buzzer highlighted on the Pinoo Moto board](../assets/moto-kart-dahili-buzzer.jpg)

!!! info "Info"

    The built-in buzzer is **passive**: it beeps at the frequency (Hz) you drive it with, so it can play melodies with different notes. The [Buzzer Module](../modules/buzzer.md) that you plug into a port is **active** and beeps at a single fixed tone. When you give `PINOO_INTERNAL_BUZZER` in your code, the passive type is chosen automatically.

### Data Flow Diagram

```mermaid
graph LR
    PinooCard["Pinoo Moto (Built-in)"] -->|"Built-in (Pin 8)"| Modul["Built-in Buzzer"]
```

***

## 2. Using It with the Pinoo SDK (Arduino C++)

The code below is a control program that shows the basic use of this component with the **Pinoo SDK**.

```cpp
/**
 * @file Internal_Components.ino
 * @brief Bilingual (TR/EN) example for Pinoo Moto on-board components.
 * 
 * Bu örnek Pinoo Moto kartındaki dahili LED (D13), pasif buzzer (D8) ve 
 * RGB LED şeridinin (D9 pinine bağlı NeoPixel zinciri) kullanımını gösterir.
 * 
 * This example shows the usage of on-board components of Pinoo Moto:
 * LED (D13), Passive Buzzer (D8), and RGB LED strip (NeoPixel chain on Pin D9).
 */

#include <Pinoo.h>

// Built-in component declarations
Pinoo_Led dahiliLed(PINOO_INTERNAL_LED);               // On-board LED (D13)
Pinoo_Buzzer dahiliBuzzer(PINOO_INTERNAL_BUZZER, PASSIVE_BUZZER); // On-board passive buzzer (D8)
Pinoo_RgbLed dahiliRgb(PINOO_INTERNAL_RGB, 2);         // On-board RGB LEDs (2 on D9)

void setup() {
  Serial.begin(9600);
  
  // Initialize the components
  dahiliLed.begin();
  dahiliBuzzer.begin();
  dahiliRgb.begin();

  // Set the RGB LED brightness
  dahiliRgb.setBrightness(50);

  Serial.println("Pinoo Moto Internal Components Ready");
}

void loop() {
  // Turn on the LED, make the RGB LEDs red and play a tone on the buzzer
  dahiliLed.turnOn();
  dahiliRgb.setColorAll(255, 0, 0); // Red
  dahiliBuzzer.playTone(1000);      // Play a 1000 Hz tone
  delay(1000);

  // Turn off the LED and RGB LEDs, stop the buzzer
  dahiliLed.turnOff();
  dahiliRgb.clear();
  dahiliBuzzer.stop();
  delay(1000);

  // Make the RGB LEDs green
  dahiliRgb.setColor(0, 0, 255, 0); // LED 0 green
  dahiliRgb.setColor(1, 0, 255, 0); // LED 1 green
  delay(1000);
  dahiliRgb.clear();
}
```

***

## 3. Functions Used

| Function                     | What does it do?                                                                |
| ---------------------------- | ------------------------------------------------------------------------------- |
| `begin()`                    | Gets the buzzer pin ready.                                                      |
| `playTone(frequency)`        | Starts beeping at the given frequency (Hz) and keeps going until you call `stop()`. |
| `playTone(frequency, time)`  | Beeps at the given frequency for the given time (ms).                           |
| `stop()`                     | Stops the sound.                                                                |

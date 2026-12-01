---
icon: material/vector-polyline
---

# What Is the Line Tracking Sensor? How Do You Use It?

The line tracking sensor is an input module that detects whether there is a black line on the floor. It has two sensors on it, one on the left and one on the right. With these two sensors, you can tell whether the robot is to the right of the line, to the left of it, or right on top of it. Line-following robot cars are built with this module.

!!! info "Info"

    **Ports you can plug it into:** Port 6, 7, 8 (two analog). You can see the map of the ports on the [Pinoo ESP32 Board Map](../basics/board-map.md) page.

![Line Tracking Sensor, highlighted on the Pinoo module chart](../assets/modul-cizgi-izleme-sensoru.jpg)

***

## 1. How Does It Work?
Each sensor shines infrared light onto the floor and measures the light that bounces back. A white floor reflects a lot of light, while a black line reflects only a little. The sensor gives this difference as **a number between 0 and 1023**. Whether the number is bigger on white or on black can depend on the floor and on how high the sensor is, so the first time you use it, you look at the values and pick a **threshold**. A value above the threshold counts as "line found".

| Left sensor | Right sensor | What it means |
| --- | --- | --- |
| Line found | Line found | The robot is on the line (or at a junction) |
| Line found | No line | The line is on the left, you need to turn left |
| No line | Line found | The line is on the right, you need to turn right |
| No line | No line | The line is lost |

***

## 2. Connection and Pins

This module must be connected to a port on the Pinoo ESP32 that has the right features (in code, a port is called a DOOR).

| Board Model | Usable Ports (Doors) |
| --- | --- |
| **Pinoo ESP32** | Port 6, 7, 8 |

!!! warning "Watch out"

    This module uses two analog signals (pin4 and pin2 of the port). When Wi-Fi is on, **Port 6 and Port 7** can't read analog values (ADC2). For projects connected to the internet, use **Port 8**.

### Connection Diagram

```mermaid
graph LR
    PinooCard["Pinoo ESP32 board"] -->|"Analog port (5, 6, 7, 8, 9)"| RJ11_Kablo["RJ11 connection cable"]
    RJ11_Kablo --> Modul["Line Tracking Sensor"]
```

***

## 3. Using It with the Pinoo SDK (Arduino C++)

The code below is an example for this module written with the **Pinoo SDK**. In the example, the module is connected to **Port 8**. You can also open it in Arduino IDE from **File > Examples > Pinoo Modules > Pinoo\_ESP32 > LineTracker**.

```cpp
/**
 * @file LineTracker.ino
 * @brief Pinoo ESP32 Shield — Çizgi İzleme modülü kullanım örneği.
 *
 * Bu örnek Port 8'e bağlı olan kızılötesi Çizgi İzleme (Line Tracker) sensörünün
 * siyah/beyaz zemin değerlerini okumayı gösterir.
 *
 * UYARI: Çizgi İzleme modülü ANALOGDUR (sol ve sağ sensör 0-1023 değer verir), bu yüzden
 * iki analog girişi olan bir porta (Joystick'in bağlandığı port) takılmalıdır.
 *
 * Bilingual (TR/EN) Line Tracker sensor example for Pinoo ESP32 Shield.
 */

#include <Pinoo.h>

#if !defined(ARDUINO_ARCH_ESP32)
  #error "This example is only for Pinoo ESP32 Shield."
#endif

// Line Tracker on Port 8 (two analog inputs, ADC1: works together with Wi-Fi)
Pinoo_LineTracker tracker(DOOR8);

void setup() {
  Serial.begin(115200);
  tracker.begin(); // Start the line tracker
  tracker.setThreshold(512); // Line threshold (0-1023)
}

void loop() {
  // Read whether the left and right sensors see the line
  // (black or white)
  Serial.print("Left Sensor: ");
  Serial.print(tracker.readLeft());
  Serial.print(tracker.isOnLineLeft() ? " (BLACK)" : " (WHITE)");
  Serial.print(" | Right Sensor: ");
  Serial.print(tracker.readRight());
  Serial.println(tracker.isOnLineRight() ? " (BLACK)" : " (WHITE)");

  delay(200);
}
```

### What will you see?

Open the Serial Monitor at 115200 baud. Put white paper under the sensor first, then black tape, and look at the numbers of the two sensors. Pick a number halfway between the white and black values and write it inside `tracker.setThreshold(...)`. From then on, the lines switch between `WHITE` and `BLACK`.

***

## 4. Functions Used

| Function | What does it do? |
| --- | --- |
| `begin()` | Prepares the sensor pins. Called once inside `setup()`. |
| `readLeft()` | Gives the analog value of the left sensor (0–1023). |
| `readRight()` | Gives the analog value of the right sensor (0–1023). |
| `setThreshold(threshold)` | Sets the threshold value for the line (0–1023, default 512). |
| `isOnLineLeft()` | Returns `true` if the left value is above the threshold. |
| `isOnLineRight()` | Returns `true` if the right value is above the threshold. |

***

## 5. Common Mistakes

| Symptom | Possible cause | Fix |
| --- | --- | --- |
| Compile error `E04` | The module needs a port with two analog inputs | Use `DOOR6`, `DOOR7` or `DOOR8` |
| The module doesn't work | The cable is in the wrong port, or the port in the code is different | Compare the cable with the `DOORn` in the code |
| `BLACK` / `WHITE` always shows the same thing | The threshold doesn't suit your floor | Look at the values in the Serial Monitor and adjust it with `setThreshold` |
| The values are all over the place | The sensor is too far from the floor | Move the sensor closer to the floor |

***

## Next Step

To explore the other modules, see the [Using the Modules](led.md) section. To see which module goes into which port, see the [Board Map](../basics/board-map.md) page.

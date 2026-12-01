---
icon: material/vector-polyline
---

# What Is the Line Tracking Sensor? How Do You Use It?

The line tracking sensor is an input module that detects whether there is a black line on the floor. It has two sensors on it, one on the left and one on the right. With these two sensors, you can tell whether the robot is to the right of the line, to the left of it, or right on top of it. Line-following robot cars are built with this module.

!!! info "Info"

    **Port it can be plugged into:** Port 3 (red-yellow). This module works in **analog**, so it needs a port with two analog inputs. You can see the map of the ports on the [Pinoo Moto Board Map](../basics/board-map.md) page.

![The line tracking sensor highlighted in the Pinoo module chart](../assets/moto-modul-cizgi-izleme-sensoru.jpg)

***

## 1. How Does It Work?

Each sensor shines infrared light on the floor and measures the light that bounces back. A white floor reflects a lot of light, while a black line reflects only a little. The sensor gives this difference as **a number between 0 and 1023**. Whether the number is bigger on white or on black can depend on the floor and on how high the sensor is, so the first time you use it, you look at the values and pick a **threshold**. A value above the threshold counts as "line detected".

| Left sensor   | Right sensor  | What it means                                      |
| ------------- | ------------- | -------------------------------------------------- |
| Line detected | Line detected | The robot is on the line (or at a crossing)        |
| Line detected | No line       | The line is on the left, you need to turn left     |
| No line       | Line detected | The line is on the right, you need to turn right   |
| No line       | No line       | The line is lost                                   |

***

## 2. Connection and Pins

The module gives two analog signals, so on the Pinoo Moto it goes into **Port 3**. Both pins of Port 3 are analog inputs only, which is a perfect fit for this module.

| Board Model    | Ports You Can Use                                  |
| -------------- | -------------------------------------------------- |
| **Pinoo Moto** | Port 3 (Port 4 also works, but is not recommended) |

| Sensor       | Port pin  |
| ------------ | --------- |
| Left sensor  | pin4 (A6) |
| Right sensor | pin2 (A7) |

!!! warning "Watch out"

    Port 1 and Port 2 are digital ports. If you plug this module in there, you'll get a compile error (`E04`). Port 4 can read analog values, but it is the I2C line shared with the motor driver. You'll be using motors in a line-following car, so plug the module into Port 3, not Port 4.

### Connection Diagram

```mermaid
graph LR
    PinooCard["Pinoo Moto Board"] -->|"Port 3 (Red-Yellow)"| RJ11_Kablo["RJ11 Connection Cable"]
    RJ11_Kablo --> Modul["Line Tracking Sensor"]
```

***

## 3. Using It with the Pinoo SDK (Arduino C++)

The code below prints the left and right values of the line tracking sensor connected to Port 3 to the Serial Monitor, and shows whether there is a line based on the threshold.

```cpp
/**
 * @file LineTracker.ino
 * @brief Bilingual (TR/EN) example for Pinoo Line Tracker module.
 * 
 * Bu örnek Door 3'a bağlı Çizgi İzleme Sensörü modülünün kullanımını gösterir.
 * Modül ANALOG çalışır: sol ve sağ sensör 0-1023 arası değer verir. Bu yüzden iki analog
 * girişi olan bir kapıya (Joystick'in bağlandığı kapı) takılır. Değerler zemine ve sensör
 * yüksekliğine göre değişir: önce Seri Monitör'den kendi zemindeki değerlere bak, sonra
 * setThreshold() ile eşiği ayarla. Eşiğin üstündeki değer "çizgi var" sayılır.
 * 
 * This example demonstrates usage of the Line Tracker module connected to Door 3.
 * The module is ANALOG: the left and right sensors return a value between 0 and 1023.
 * It therefore connects to a door with two analog inputs (the same door type as the Joystick).
 * Values depend on the surface and sensor height: check the Serial Monitor on your own surface
 * first, then tune setThreshold(). A reading above the threshold counts as "line detected".
 */

#include <Pinoo.h>

// Line Tracker connected to Door 3 (two analog inputs)
Pinoo_LineTracker tracker(DOOR3);

void setup() {
  Serial.begin(9600);
  tracker.begin(); // Initialize the tracker

  // Line threshold (0-1023, default 512)
  tracker.setThreshold(512);
}

void loop() {
  // Read the left and right sensor values
  int leftValue = tracker.readLeft();
  int rightValue = tracker.readRight();

  Serial.print("Left: ");
  Serial.print(leftValue);
  Serial.print(tracker.isOnLineLeft() ? " (BLACK)" : " (WHITE)");
  Serial.print(" | Right: ");
  Serial.print(rightValue);
  Serial.println(tracker.isOnLineRight() ? " (BLACK)" : " (WHITE)");

  delay(200);
}
```

You can open this code in the Arduino IDE from **File > Examples > Pinoo Modules > Pinoo\_Moto > LineTracker**.

### What will you see?

Open the Serial Monitor at 9600 baud. Put white paper under the sensor first, then black tape, and look at the numbers of the two sensors. The numbers change clearly. Pick a number halfway between the white and black values and write it inside `tracker.setThreshold(...)`. From then on, the lines switch between `WHITE` and `BLACK`.

***

## 4. Functions Used

| Function                  | What does it do?                                                      |
| ------------------------- | --------------------------------------------------------------------- |
| `begin()`                 | Gets the sensor pins ready. Call it once inside `setup()`.            |
| `readLeft()`              | Gives the analog value of the left sensor (0–1023).                   |
| `readRight()`             | Gives the analog value of the right sensor (0–1023).                  |
| `setThreshold(threshold)` | Sets the threshold value for the line (0–1023, default 512).          |
| `isOnLineLeft()`          | Returns `true` if the left value is above the threshold.              |
| `isOnLineRight()`         | Returns `true` if the right value is above the threshold.             |

***

## 5. Common Mistakes

| Symptom                                   | Possible cause                                                    | Fix                                                              |
| ----------------------------------------- | ----------------------------------------------------------------- | ---------------------------------------------------------------- |
| Compile error `E04`                       | The module was set to a port without two analog inputs            | Use `DOOR3`                                                      |
| The values never change                   | The module is plugged into Port 1 or 2 (digital ports)            | Plug it into Port 3, and also check the `DOOR3` in your code     |
| `BLACK` / `WHITE` always shows the same   | The threshold doesn't suit your floor                             | Look at the values in the Serial Monitor and adjust `setThreshold` |
| The values jump around                    | The sensor is too far from the floor                              | Move the sensor closer to the floor                              |

For more fixes, see the [Troubleshooting](../troubleshooting.md) page.

***

## Next Step

You can combine the line tracking sensor with DC motors to build a line-following car. To drive the DC motors, see the [Motor Channel Map](../motors/channel-map.md) page.

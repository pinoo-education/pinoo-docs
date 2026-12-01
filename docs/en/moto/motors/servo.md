---
icon: material/rotate-right
---

# What Is a Servo & How Do You Use It?

A servo motor is a motor that moves to the **angle** you give it (0 – 180 degrees) and stays there. It is used for things like robot arms, door latches and turning a camera.

![The servo motor module highlighted in the Pinoo module chart](../assets/moto-modul-servo-motor-modulu.jpg)

***

## 1. Hardware and Channels

On the Pinoo Moto, a servo is **not** connected to an RJ11 port. A servo is connected to **a single channel** of the board's motor driver (PCA9685). In your code, you give a channel number from 0 to 15 with `Pinoo_Servo(channel)`.

On the board there is a row of pins with 16 columns set aside for servos. It has three rows: **SIGNAL** (yellow) at the top, **VM2** (red) in the middle and **GND** at the bottom. The signal wire of the servo cable goes to the SIGNAL row, the power wire to the VM2 row, and the ground wire to the GND row:

![The servo SIGNAL, VM2 and GND pin rows highlighted on the Pinoo Moto board](../assets/moto-kart-servo-signal-pinleri.jpg)

| Channel range | Driver block |
| ------------- | ------------ |
| 0 – 3         | Driver 1     |
| 4 – 7         | Driver 2     |
| 8 – 11        | Driver 3     |
| 12 – 15       | Driver 4     |

!!! warning "Warning"

    The channel you choose for a servo conflicts with the DC motor or stepper motor that uses the same channel. For example, channel 8 belongs to the same block as `MOTOR5` and `STEPPER3`. The example on this page uses channel 8 so that it doesn't conflict with the channels used in the other motor examples (`MOTOR1/2`, `STEPPER2`). For details, see the [Motor Channel Map](channel-map.md) page.

!!! danger "Important"

    If you declare a servo with a port, like `Pinoo_Servo(DOOR1)`, you'll get a compile error (**E14**) on the Moto. On the Moto, use a channel number for the servo.

!!! info "Info"

    **Servo and DC motor in the same program:** The motor driver has a single PWM frequency. The `begin()` call sets it to 50 Hz for the servo. In our test on the Pinoo Moto, the DC motors kept turning at the same speed after the servo was started, so you can use them together. Still, don't use a servo and a DC motor in the same driver block.

***

## 2. Using It with the Pinoo SDK (Arduino C++)

```cpp
/**
 * @file Servo.ino
 * @brief Bilingual (TR/EN) example for Pinoo Servo motor module.
 * 
 * Bu örnek Pinoo Moto'nun motor sürücüsünün (PCA9685) 8. kanalına bağlı servo motorun nasıl kontrol edileceğini gösterir.
 * Pinoo Moto'da servo bir kapıya (DOOR) değil, motor sürücü kanalına (0-15) bağlanır.
 * This example demonstrates how to control a servo motor connected to channel 8 of the Pinoo Moto motor driver (PCA9685).
 * On Pinoo Moto a servo connects to a motor driver channel (0-15), not to a door.
 */

#include <Pinoo.h>

// Servo motor connected to PCA9685 channel 8 (driver block 3)
Pinoo_Servo myServo(8);

void setup() {
  myServo.begin(); // Initialize the servo
}

void loop() {
  // Move to 0 degrees
  myServo.write(0);
  delay(1000);

  // Move to 90 degrees
  myServo.write(90);
  delay(1000);

  // Move to 180 degrees
  myServo.write(180);
  delay(1000);
}
```

### What will you see?

The servo arm moves to 0°, 90° and 180°, one second apart, and the loop repeats.

***

## 3. Functions

| Function                     | What does it do?                                             |
| ---------------------------- | ------------------------------------------------------------ |
| `Pinoo_Servo servo(channel)` | Declares the servo on a driver channel from 0 to 15.         |
| `begin()`                    | Starts the servo (sets the driver's frequency to 50 Hz).     |
| `write(angle)`               | Moves the servo to an angle between 0 and 180 degrees.       |
| `read()`                     | Returns the last angle you gave.                             |
| `detach()`                   | Stops the servo signal; the servo is released.               |

***

## 4. Common Mistakes

| Symptom                                                  | Possible cause                                       | Fix                                                    |
| -------------------------------------------------------- | ---------------------------------------------------- | ------------------------------------------------------ |
| The servo shakes / not enough power                      | The servo is powered from USB                        | Connect external power to VM2 (servos are powered from VM2)                       |
| The servo doesn't turn at all                            | The cable is the wrong way round or on the wrong channel | Check the channel number and the cable direction   |
| Compile error E14                                        | `Pinoo_Servo(DOOR1)` was written                     | Use a channel number, like `Pinoo_Servo(8)`            |
| I used the same channel for a servo and a DC/stepper motor | Channel conflict                                   | See the [Motor Channel Map](channel-map.md)            |

***

## 5. Next Step

* [DC Motor](dc-motor.md)
* [Stepper Motor](stepper-motor.md)
* [Motor Channel Map](channel-map.md)

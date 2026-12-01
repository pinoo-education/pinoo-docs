---
icon: material/cog-sync
---

# What Is a Stepper Motor & How Do You Use It?

A stepper motor is a motor that turns in small **steps** instead of full turns. Because you know how far it turns with each step, it is used in printers, CNC machines and jobs that need precise positioning. The Pinoo Moto can drive **up to 4 stepper motors**.

***

## 1. Hardware and Channels

A stepper motor uses **a whole driver block** (4 channels) of the board's motor outputs. Stepper motors are connected to the **white connectors on the left and right edges** of the board: there are two on the left, one above the other, and two on the right, one above the other, so four stepper motor inputs in total:

![The stepper motor inputs (the four connectors on the left and right edges) highlighted on the Pinoo Moto board](../assets/moto-kart-step-motor-girisleri.jpg)

| Name to use in code | Driver block | PCA9685 channels |
| ------------------- | ------------ | ---------------- |
| `STEPPER1`          | Driver 1     | 0 – 3            |
| `STEPPER2`          | Driver 2     | 4 – 7            |
| `STEPPER3`          | Driver 3     | 8 – 11           |
| `STEPPER4`          | Driver 4     | 12 – 15          |

!!! warning "Warning"

    The DC motor channels in the same block can't be used together with the stepper motor. For example, `STEPPER1` uses the same channels as `MOTOR1` and `MOTOR2`. The example on this page uses `STEPPER2` so that it doesn't conflict with Driver 1, which `MOTOR1` belongs to. For details, see the [Motor Channel Map](channel-map.md) page.

!!! warning "Warning"

    The motor gets its power from the **VM1 / VM2** inputs. USB isn't enough. **Pinoo AVR Boards > Pinoo Moto** must be selected as the board.

***

## 2. Using It with the Pinoo SDK (Arduino C++)

```cpp
/**
 * @file StepperMotor.ino
 * @brief Bilingual (TR/EN) example for Pinoo Stepper motor module.
 * 
 * Bu örnek kartın motor sürücü çıkışına bağlı bir step motorun nasıl kontrol edileceğini gösterir.
 * This example demonstrates how to control a stepper motor connected to the card's motor driver output.
 */

#include <Pinoo.h>

// Stepper motor on channel STEPPER2 (driver block 2, PCA9685 channels 4-7)
// Channels: STEPPER1=0-3, STEPPER2=4-7, STEPPER3=8-11, STEPPER4=12-15
Pinoo_Stepper stepper(STEPPER2);

void setup() {
  stepper.begin(); // Initialize the stepper motor
}

void loop() {
  // Rotate 64 steps clockwise (with a 5 ms delay)
  stepper.stepCW(64, 5);
  delay(1000); // Wait 1 second

  // Rotate 64 steps counter-clockwise (with a 5 ms delay)
  stepper.stepCCW(64, 5);
  delay(1000); // Wait 1 second

  // Release the motor coils (to prevent overheating)
  stepper.stop();
  delay(2000); // Wait 2 seconds
}
```

### What will you see?

The motor turns 64 steps clockwise, then 64 steps the other way. Then the coils are released (the motor turns freely) and the loop repeats.

***

## 3. Functions

| Function                          | What does it do?                                                                                                        |
| --------------------------------- | ----------------------------------------------------------------------------------------------------------------------- |
| `Pinoo_Stepper stepper(STEPPER2)` | Declares the stepper motor in block `STEPPER1` … `STEPPER4`.                                                            |
| `begin()`                         | Starts the driver.                                                                                                      |
| `stepCW(steps, wait_ms)`          | Turns the given number of steps clockwise. The wait (5 ms by default) is the time between steps. A smaller value is faster. |
| `stepCCW(steps, wait_ms)`         | Turns counter-clockwise.                                                                                                |
| `stop()`                          | Cuts the power to the coils. The motor doesn't heat up, but it doesn't hold its position.                               |

!!! info "Info"

    The number of steps needed for one full turn depends on the motor. First try `stepCW(64, 5)`, watch how far it turns, and adjust the number of steps.

***

## 4. Common Mistakes

| Symptom                                                   | Possible cause                                                  | Fix                                                                       |
| --------------------------------------------------------- | --------------------------------------------------------------- | ------------------------------------------------------------------------- |
| The motor shakes but doesn't turn                         | The wait is too short, or the coil wires are in the wrong order | Increase the wait value (e.g. 10 ms) and check the wire order             |
| The motor doesn't move at all                             | No external power, or "Pinoo ONE" is selected as the board      | Check the VM1/VM2 power and select **Pinoo Moto** as the board            |
| A DC motor is running at the same time and both act strangely | You used the same block in two places (`STEPPER1` + `MOTOR1`) | Use different blocks, following the [Motor Channel Map](channel-map.md) |
| Compile error with `Pinoo_Stepper stepper;`               | On the Moto you must give a channel                             | Write `Pinoo_Stepper stepper(STEPPER2);`                                  |

***

## 5. Next Step

* [DC Motor](dc-motor.md)
* [Servo Motor](servo.md)
* [Motor Channel Map](channel-map.md)

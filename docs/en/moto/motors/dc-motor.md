---
icon: material/engine
---

# What Is a DC Motor & How Do You Use It?

A DC motor is the most common kind of motor. It turns using electricity from a battery. The motors that turn the wheels of a robot car are usually DC motors. The Pinoo Moto can drive **up to 8 DC motors** independently. You set their direction and speed with code.

***

## 1. Hardware and Channels

DC motors are connected from outside to the board's **motor outputs** (not to the RJ11 ports). The white connectors along the top edge of the board are the motor outputs. Whichever output you connect a motor to, you choose that channel in your code:

![The motor outputs highlighted on the Pinoo Moto board](../assets/moto-kart-dc-motor-cikislari.jpg)

| Name to use in code | Driver block |
| ------------------- | ------------ |
| `MOTOR1`, `MOTOR2`  | Driver 1     |
| `MOTOR3`, `MOTOR4`  | Driver 2     |
| `MOTOR5`, `MOTOR6`  | Driver 3     |
| `MOTOR7`, `MOTOR8`  | Driver 4     |

On the Pinoo Moto there is no "left" or "right" motor. All 8 outputs are independent from each other: you can connect any motor to any output, then write that output's name (`MOTOR1` … `MOTOR8`) in your code.

!!! info "Info"

    Each driver block can drive two DC motors. If you also use the same block for a stepper motor or a servo, there will be a conflict. For details, see the [Motor Channel Map](channel-map.md) page.

!!! warning "Warning"

    The motors get their power from the **VM1 / VM2** inputs. USB only runs the board; it isn't enough to turn the motors. If a motor doesn't turn, check the external power first.

!!! danger "Important"

    In the Arduino IDE, **Pinoo AVR Boards > Pinoo Moto** must be selected as the board. If you select "Arduino Uno", the code won't compile and you'll get the error `Pinoo.h: No such file or directory`, because the Pinoo library only shows up when a Pinoo board is selected. If this happens, change the board to **Pinoo Moto**. See [Troubleshooting](../troubleshooting.md).

***

## 2. Using It with the Pinoo SDK (Arduino C++)

The example below runs two motors connected to the `MOTOR1` and `MOTOR2` outputs in this order: forward, stop, backward and brake.

```cpp
/**
 * @file DcMotor.ino
 * @brief Bilingual (TR/EN) example for Pinoo Moto DC motor outputs.
 * 
 * Pinoo Moto üzerinde 8 adet DC motor çıkışı vardır: MOTOR1 ... MOTOR8.
 * "Sol" / "sağ" ayrımı yoktur; her çıkış bağımsızdır ve istediğin motoru istediğin
 * çıkışa bağlayabilirsin. Bu örnek MOTOR1 ve MOTOR2'ye bağlı iki motoru sürer.
 * Sürücü blokları: MOTOR1+MOTOR2, MOTOR3+MOTOR4, MOTOR5+MOTOR6, MOTOR7+MOTOR8.
 * 
 * Pinoo Moto has 8 DC motor outputs: MOTOR1 ... MOTOR8.
 * There is no "left" / "right": every output is independent and you can connect
 * any motor to any output. This example drives two motors on MOTOR1 and MOTOR2.
 * Driver blocks: MOTOR1+MOTOR2, MOTOR3+MOTOR4, MOTOR5+MOTOR6, MOTOR7+MOTOR8.
 */

#include <Pinoo.h>

// Declare the motors (MOTOR1 ... MOTOR8)
Pinoo_DcMotor motor1(MOTOR1);
Pinoo_DcMotor motor2(MOTOR2);

void setup() {
  motor1.begin();  // Initialize the motors
  motor2.begin();
}

void loop() {
  // Drive the motors forward at full speed
  motor1.setSpeed(255);
  motor2.setSpeed(255);
  delay(2000);

  // Stop the motors
  motor1.stop();
  motor2.stop();
  delay(1000);

  // Drive the motors backward at full speed
  motor1.setSpeed(-255);
  motor2.setSpeed(-255);
  delay(2000);

  // Lock the motors (active brake)
  motor1.brake();
  motor2.brake();
  delay(2000);
}
```

### What will you see?

The motors turn forward for 2 seconds, stop for 1 second, turn backward for 2 seconds, then brake for 2 seconds, and the loop starts again. If a motor turns the wrong way, swap the motor's two wires at the output or flip the sign of the speed.

***

## 3. Functions

| Function                      | What does it do?                                                                 |
| ----------------------------- | -------------------------------------------------------------------------------- |
| `Pinoo_DcMotor motor(MOTOR1)` | Declares the motor on channel `MOTOR1` … `MOTOR8`.                               |
| `begin()`                     | Starts the motor driver. Call it once inside `setup()`.                          |
| `setSpeed(speed)`             | Speed and direction: `-255` (full speed backward) … `0` (stop) … `255` (full speed forward). |
| `stop()`                      | Releases the motor; it slows down by itself and stops.                           |
| `brake()`                     | Locks the motor and stops it quickly (active brake).                             |

***

## 4. Common Mistakes

| Symptom                                                        | Possible cause                                                         | Fix                                                                                          |
| -------------------------------------------------------------- | ---------------------------------------------------------------------- | -------------------------------------------------------------------------------------------- |
| The motor doesn't turn at all                                  | No external power (VM1/VM2), or "Pinoo ONE" is selected as the board   | Check the power and select **Pinoo Moto** as the board                                       |
| The motor turns the wrong way                                  | The wires are connected the other way round                            | Swap the wires or use `setSpeed(-speed)`                                                     |
| The motor is very slow / shakes                                | A low speed value (e.g. 30) isn't enough to turn the motor             | Increase the speed (try 100 or more)                                                         |
| The motor acts strangely when it shares a block with a servo  | Two types of motor are used in the same driver block                   | Plug the servo and the DC motor into different blocks, see [Motor Channel Map](channel-map.md) |

***

## 5. Next Step

* [Stepper Motor](stepper-motor.md)
* [Servo Motor](servo.md)
* [Motor Channel Map](channel-map.md)

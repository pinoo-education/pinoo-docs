---
icon: material/sitemap
---

# Motor Channel Map

On the Pinoo Moto, DC motors, stepper motors and servo motors all come from the same **16-channel motor driver** (PCA9685). On this page you'll learn which motor goes to which channel and which ones can't be used at the same time.

***

## 1. How Does the Motor System Work?

![Pinoo Moto motor channel map](../assets/moto-motor-kanal-haritasi.svg)

The main processor on the board (ATmega328P) talks to the motor driver over the I2C line (A4 / A5). The driver makes 16 PWM channels, and these channels go to 4 TB6612 motor driver chips. Each chip makes a **block of 4 channels**:

* A block can drive **two DC motors**,
* or it can drive **one stepper motor**,
* or it can be used as **servo** channels.

The motors get their power from the VM1 / VM2 power lines.

***

## 2. Channel Table

| Driver block | PCA channels | DC motors                             | Stepper motor | Servo channels |
| ------------ | ------------ | ------------------------------------- | ------------- | -------------- |
| **Driver 1** | 0 – 3        | `MOTOR1` (0, 1) + `MOTOR2` (2, 3)     | `STEPPER1`    | 0 – 3          |
| **Driver 2** | 4 – 7        | `MOTOR3` (4, 5) + `MOTOR4` (6, 7)     | `STEPPER2`    | 4 – 7          |
| **Driver 3** | 8 – 11       | `MOTOR5` (8, 9) + `MOTOR6` (10, 11)   | `STEPPER3`    | 8 – 11         |
| **Driver 4** | 12 – 15      | `MOTOR7` (12, 13) + `MOTOR8` (14, 15) | `STEPPER4`    | 12 – 15        |

On the Moto there is no left or right motor: the 8 motor outputs are independent from each other, and you choose them in code with the names `MOTOR1` … `MOTOR8`.

!!! danger "Important"

    **Important rule:** Don't use the same channel with two different motor objects. The safest way is to use a driver block for only one type of motor at a time. In a test on the Pinoo Moto, when `MOTOR1` and `STEPPER1` were run together, neither of them worked properly.

    * `STEPPER1` uses all of channels 0–3. That's why it can't run together with `MOTOR1` (channels 0, 1) and `MOTOR2` (channels 2, 3).
    * `Pinoo_Servo(2)` uses channel 2. This channel is one of `MOTOR2`'s channels, so it can't be used together with `MOTOR2`.
    * `MOTOR1` and `STEPPER2` use different channels, so they can work together.

***

## 3. Example Without Conflicts

In the example below, each motor is in a different driver block, so there are no conflicts:

| Motor         | Object           | Driver block |
| ------------- | ---------------- | ------------ |
| DC motor      | `MOTOR1`         | Driver 1     |
| Stepper motor | `STEPPER2`       | Driver 2     |
| Servo         | `Pinoo_Servo(8)` | Driver 3     |

```cpp
#include <Pinoo.h>

// DC motor on the MOTOR1 channel (Driver 1)
Pinoo_DcMotor dcMotor(MOTOR1);

// Stepper motor on the STEPPER2 channel (Driver 2)
Pinoo_Stepper stepper(STEPPER2);

// Servo on channel 8 (Driver 3)
Pinoo_Servo servo(8);

void setup() {
  dcMotor.begin();
  stepper.begin();
  servo.begin();
}

void loop() {
  // 1. DC motor test
  dcMotor.setSpeed(255);   // Full speed forward
  delay(1500);
  dcMotor.setSpeed(-255);  // Full speed backward
  delay(1500);
  dcMotor.stop();          // Stop the motor
  delay(1000);

  // 2. Stepper motor test
  stepper.stepCW(100, 5);  // 100 steps clockwise
  delay(1000);
  stepper.stepCCW(100, 5); // 100 steps counter-clockwise
  delay(1000);
  stepper.stop();          // Release the coils
  delay(1000);

  // 3. Servo test
  servo.write(0);
  delay(1000);
  servo.write(90);
  delay(1000);
  servo.write(180);
  delay(1000);
  servo.detach();          // Release the servo
  delay(2000);
}
```

You can also open this code in the Arduino IDE from **File > Examples > Pinoo Modules > Pinoo\_Moto > Motors\_Control**.

***

## 4. How Do You Drive a DC Motor?

Each DC motor uses two channels: one channel sets the **direction**, the other sets the **speed**.

* `setSpeed(255)`: Full speed forward.
* `setSpeed(-255)`: Full speed backward.
* `setSpeed(0)` or `stop()`: The motor runs free.
* `brake()`: Locks the motor. Use it to stop quickly.

The speed value goes from **-255 to 255**.

***

## 5. Common Mistakes

| Symptom                                    | Possible cause                                                  | Fix                                                            |
| ------------------------------------------ | --------------------------------------------------------------- | -------------------------------------------------------------- |
| The motor doesn't turn at all              | Motor power (VM) is not connected                               | Connect a suitable power source to the VM input                |
| Both motors act strangely                  | Channels in the same block are used by two different objects    | Check the table and give each motor its own driver block       |
| The motor turns the wrong way              | The motor's wires are plugged in the other way round            | Swap the wires or change the sign of the `setSpeed` value      |
| The motor doesn't work on the expected channel | The wrong board is selected in the Arduino IDE              | Select **Pinoo AVR Boards > Pinoo Moto**                       |

For more fixes, see the [Troubleshooting](../troubleshooting.md) page.

***

## Next Step

* [What Is a DC Motor & How Do You Use It?](dc-motor.md)
* [What Is a Stepper Motor & How Do You Use It?](stepper-motor.md)
* [What Is a Servo & How Do You Use It?](servo.md)

---
icon: material/engine
---

# 6. Your First Motor

Motors are what Pinoo Moto does best. Now we'll spin a **DC motor** forward and backward.

!!! danger "Motors don't run on USB"

    The USB cable only powers the board itself. To spin motors, you need to connect external power (for example a 4 × AA battery holder) to the **VM1 / VM2** input.

## Connection

<div class="pinoo-steps" markdown>

### Plug in the motor

Plug the DC motor's cable into the white socket marked **M1A** in the top right corner of the board. In code, this socket is called `MOTOR1`.

![The motor outputs highlighted on the Pinoo Moto board](../assets/moto-kart-dc-motor-cikislari.jpg){ width="460" }

### Connect the external power

Connect the battery holder's **red (+)** wire to **VM1** and its **black (−)** wire to **GND** with the screws. Tighten the screws with a small screwdriver.

!!! warning "Don't connect the wires the wrong way round"

    Red always goes to **VM1**, black always goes to **GND**. If you're not sure, ask an adult for help.

### Plug the board into the computer

Plug in the USB cable too. Both can stay plugged in while the code uploads.

</div>

## Write and upload the code

```cpp title="IlkMotor.ino"
#include <Pinoo.h>

Pinoo_DcMotor motor(MOTOR1);   // The M1A socket in the top right

void setup() {
  motor.begin();
}

void loop() {
  motor.setSpeed(200);    // Forward (speed from 0 to 255)
  delay(2000);            // 2 seconds

  motor.stop();           // Stop
  delay(1000);

  motor.setSpeed(-200);   // Backward (negative number = reverse direction)
  delay(2000);

  motor.stop();
  delay(1000);
}
```

!!! info "How do you set the speed?"

    `setSpeed(200)` spins the motor forward. The bigger the number, the faster it goes (up to 255). A **negative** number (`-200`) spins the motor **backward**. `stop()` stops the motor.

## What should happen?

The motor spins forward for 2 seconds, stops for 1 second, spins backward for 2 seconds, stops for 1 second, and repeats this. :gear:

Congratulations, you spun your first motor with Pinoo Moto! :partying_face: Now you're one step closer to building a robot car.

## Something went wrong?

??? question "The motor doesn't spin at all"

    * Is external power connected to VM1? Make sure the batteries are charged.
    * Is the motor really plugged into the **M1A** socket? If you plugged it into another socket, write that socket's name in the code ([Motor Channel Map](../motors/channel-map.md)).
    * Is **Pinoo Moto** selected as the board?

??? question "The motor spins the wrong way"

    That's fine! Swap the motor's two wires, or flip the sign of the speeds in the code (`-200` instead of `200`).

## What's next?

<div class="grid cards" markdown>

-   :material-engine-outline:{ .lg } **Motors**

    ***

    Stepper motors, servos and the channel map for up to 8 motors.

    [:octicons-arrow-right-24: Using the Motors](../motors/index.md)

-   :material-toy-brick-outline:{ .lg } **Modules**

    ***

    Light, sound, distance, temperature... How to use every module.

    [:octicons-arrow-right-24: Using the Modules](../modules/led.md)

-   :material-car-side:{ .lg } **Robot car**

    ***

    A 4x4 car project you drive from your phone over Bluetooth.

    [:octicons-arrow-right-24: Bluetooth-Controlled 4x4 Car](../projects/bluetooth-4x4-car.md)

</div>

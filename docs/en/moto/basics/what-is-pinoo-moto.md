---
icon: material/information-outline
---

# What Is Pinoo Moto?

![](../assets/pinoo-moto-etiketli-1.png){ width="563" loading=lazy }

## What Is Pinoo Moto?

Pinoo Moto is an advanced motor control board designed for education, prototyping and robotics projects. It lets you control many motors from one place.

Because it uses the same microcontroller as the Arduino Uno, it is fully compatible with the Arduino ecosystem.

### What is it for?

With Pinoo Moto you can:

* Drive Many Motors: You can control 8 DC motors or 4 stepper motors separately, all at the same time. You can also drive servo motors from the same driver (up to 16 channels). You can find which motor is on which channel on the [Motor Channel Map](../motors/channel-map.md) page.
* Manage Different Voltages: Thanks to the VM1 and VM2 lines, you can safely power motors that run on different voltages at the same time.
* Control Wirelessly: You can control your projects from a distance with the built-in Bluetooth chip (JDY-23) or the socket for an external Wi-Fi module (ESP-01).
* Connect Modules Easily: Thanks to the RJ11 ports, you can plug in Pinoo sensors and modules and use them right away, without a mess of cables.

### Important Parts and Terms

* TB6612: The driver chip that drives the motors very efficiently. There are 4 of them on the board.
* PCA9685: The board's 16-channel motor driver. It creates the DC motor, stepper motor and servo channels.
* RJ11 Port: The 4 numbered ports that let you connect Pinoo modules quickly.
* NeoPixel RGB LED: 2 addressable LEDs made of red, green and blue that you can use for status lights or visual effects.
* Passive Buzzer: The built-in sound part that lets you make warning sounds and melodies.
* Type-C: The port that lets you power the board and upload code in a modern, practical way.

#### The simple idea is:

* You connect the power and the motors.
* You interact with Pinoo modules or sensors.
* With the code you write, you control a multi-motor system from a single board.

#### How Do You Use It?

1. Connect your motors and the Pinoo modules you need to the board.
2. Power the board with Type-C or an external power supply.
3. Open the Arduino IDE or a compatible code editor.
4. Write your code and upload it to your board.
5. Get your robot moving with Bluetooth or a cable connection.

**Next step:** [Pinoo Moto Board Map](board-map.md)

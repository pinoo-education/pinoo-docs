---
icon: material/map-outline
---

# Pinoo Moto Board Map

This page shows you at a glance where each connection is on the Pinoo Moto board and which pin it is connected to. Taking a look here before you plug in a module or write code helps you avoid plugging into the wrong port.

***

## 1. What's on the Board?

![Labeled Pinoo Moto board](../assets/pinoo-moto-etiketli-1.png){ width="563" loading=lazy }

* **4 RJ11 ports:** For plug-and-play connection of sensors and modules, without a mess of cables.
* **Motor outputs:** 8 DC motors, 4 stepper motors or up to 16 servo channels. For details, see the [Motor Channel Map](../motors/channel-map.md) page.
* **Motor power inputs (VM1 / VM2):** For powering the motors separately from the board's logic circuit.
* **Built-in parts:** User LED, passive buzzer, 2 RGB LEDs and a Bluetooth chip.
* **Sockets:** ESP-01 socket for external Wi-Fi.
* **Type-C port:** For powering the board and uploading code.

***

## 2. Port and Pin Map

![Pinoo Moto port and pin map](../assets/moto-kapi-ve-pin-haritasi-1.svg)

In code, you use each port with the names `DOOR1`, `DOOR2`, `DOOR3` and `DOOR4`. You never need to write pin numbers: the Pinoo SDK takes care of that for you.

| Port                 | Color           | pin4     | pin2     | Type                       |
| -------------------- | --------------- | -------- | -------- | -------------------------- |
| **Port 1** (`DOOR1`) | Purple / Green  | D12      | D13      | Digital, two signals       |
| **Port 2** (`DOOR2`) | Purple / Green  | D10      | D11      | Digital + PWM, two signals |
| **Port 3** (`DOOR3`) | Red / Yellow    | A6       | A7       | Analog input only          |
| **Port 4** (`DOOR4`) | Red / White     | A4 (SDA) | A5 (SCL) | I2C + analog input         |

!!! info "Info"

    **What do digital, analog and I2C mean?**

    * **Digital:** A signal with two states, like on or off. Modules such as LEDs, buttons and motion sensors use it.
    * **Analog:** The value changes gradually. It's used for measurements such as light level or soil moisture.
    * **I2C:** A way for several devices to talk over the same two wires. The LCD screen uses it.

!!! warning "Watch out"

    * **Port 3** can only do analog readings. Pins A6 and A7 can't give a digital output, so digital modules such as LEDs and buttons don't go here.
    * **Port 4** is the I2C line. The motor driver (PCA9685) uses the same line too. Digital modules (LED, button, motion sensor, etc.) can't be plugged into Port 4.
    * **Port 1's pin2 (D13)** is the same pin as the user LED on the board. If a module that uses pin2, such as the ultrasonic sensor, is plugged into Port 1, the LED on the board blinks quickly. This is normal.

***

## 3. Which Module Goes into Which Port?

![Module and port compatibility chart](../assets/moto-modul-kapi-uyumu-1.svg)

If you set a module to the wrong type of port, the Pinoo SDK gives you an error when the code is compiled. You can find out what the error messages mean on the [Troubleshooting](../troubleshooting.md) page.

***

## 4. Built-in Parts

| Part                       | Pin     | In code                 |
| -------------------------- | ------- | ----------------------- |
| User LED                   | D13     | `PINOO_INTERNAL_LED`    |
| Passive buzzer             | D8      | `PINOO_INTERNAL_BUZZER` |
| RGB LED (2, NeoPixel)      | D9      | `PINOO_INTERNAL_RGB`    |
| Bluetooth (JDY-23)         | D0 / D1 | `Pinoo_Bluetooth`       |
| ESP-01 socket              | D0 / D1 | —                       |

!!! warning "Watch out"

    Bluetooth, the ESP-01 socket and USB share the same serial line (D0 / D1). You can't upload code to the board while the ESP-01 is plugged in, so take the ESP-01 out before uploading.

The Pinoo Moto **does not have a built-in IR receiver, built-in button or built-in light sensor.**

***

## 5. Free Pins (Jumper)

On the edge of the board there are also free pins you can use directly:

* Analog: `A0`, `A1`, `A2`, `A3`
* Digital: `D2`, `D3`, `D4`, `D5`, `D6`, `D7`

***

## 6. Make Sure You Chose the Right Board

Before uploading code in the Arduino IDE, **Tools > Board > Pinoo AVR Boards > Pinoo Moto** must be selected. If you choose a general "Arduino Uno", the code won't compile and you'll get the error `Pinoo.h: No such file or directory`. If you choose **Pinoo ONE**, the code compiles, but the SDK thinks the board is a Pinoo ONE and the motor channels won't work. For setup, see the [Pinoo Boards Library](pinoo-boards-library.md) page.

***

## Next Step

* [Motor Channel Map](../motors/channel-map.md)
* [Using the Modules](../modules/led.md)

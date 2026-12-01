---
icon: material/map-outline
---

# Pinoo ESP32 Board Map

This page shows at a glance where each connection is on the Pinoo ESP32 board and which pin it is wired to. Taking a look here before you plug in a module or write code keeps you from plugging things into the wrong port.

***

## 1. What's on the Board?

![Pinoo ESP32 board (Shield V1.2)](../assets/pinoo-esp32-v1-2.png){ width="563" loading=lazy }

* **ESP32-WROOM-32D:** A microcontroller with Wi-Fi and Bluetooth built in. You don't need an extra module to connect to the internet.
* **10 RJ11 ports:** For plug-and-play connection of sensors and modules, without a tangle of wires.
* **Motor driver (L293D):** Drives 2 DC motors or 1 stepper motor.
* **Built-in parts:** User LED, 2 RGB LEDs and an infrared (IR) receiver.
* **USB port:** For powering the board and uploading code.
* **BOOT and EN buttons:** Used while uploading code and to restart the board.

***

## 2. Port and Pin Map

In code, you use each port by its name, `DOOR1` … `DOOR10`. You don't need to write pin numbers: the Pinoo SDK takes care of that for you.

| Port | Color | pin4 | pin2 | Power | Type |
| --- | --- | --- | --- | --- | --- |
| **Port 1** (`DOOR1`) | Purple | D16 | – | 5V | Digital + PWM, single signal |
| **Port 2** (`DOOR2`) | Purple | D17 | – | 5V | Digital + PWM, single signal |
| **Port 3** (`DOOR3`) | Purple / Green | D18 | D19 | 5V | Digital + PWM, dual signal |
| **Port 4** (`DOOR4`) | Purple / Green | D5 | D23 | 5V | Digital + PWM, dual signal |
| **Port 5** (`DOOR5`) | Purple / Red | D36 | D39 | 5V | **Input only**, two analog |
| **Port 6** (`DOOR6`) | Red, Purple, Green, Yellow | D27 | D14 | 3.3V | Digital + analog, dual signal |
| **Port 7** (`DOOR7`) | Red, Purple, Green, Yellow | D25 | D26 | 5V | Digital + analog, dual signal |
| **Port 8** (`DOOR8`) | Red, Purple, Green, Yellow | D32 | D33 | 3.3V | Digital + analog, dual signal |
| **Port 9** (`DOOR9`) | Red / Purple | D34 | D35 | 5V | **Input only**, two analog |
| **Port 10** (`DOOR10`) | Red / White | D21 (SDA) | D22 (SCL) | 5V | I2C |

!!! info "Info"

    **What do the colors tell you?** Purple and green mean a digital signal, red and yellow mean an analog signal, and red and white mean the I2C line. The four-color ports (6, 7, 8) can be used both as digital and as analog. This is the same color language as on the Pinoo Moto.

!!! info "Info"

    **What do digital, analog and I2C mean?**

    * **Digital:** A signal with two states, like on or off. Modules such as LEDs, buttons and motion sensors use it.
    * **Analog:** The value changes gradually. It's used for measurements such as light level or soil moisture. The Pinoo SDK converts the ESP32's analog reading to the same range as the other Pinoo boards (0–1023).
    * **I2C:** A way of communicating where several devices can talk over the same two wires. The LCD screen uses it.

!!! warning "Watch out"

    * **Port 5 and Port 9 can only read.** The pins of these ports (D34, D35, D36, D39) can't give output. Output modules such as an LED or a buzzer don't go here. They are good for input modules such as a button, tilt or motion sensor, and for analog modules such as a light sensor or potentiometer.
    * **When Wi-Fi is on, you can't read analog values from Port 6 and Port 7.** These ports are connected to the ESP32's second analog converter (ADC2), and Wi-Fi uses that converter. In internet-connected (IoT) projects, plug analog sensors into **Port 5, 8 or 9**.
    * **Port 6 and Port 8 give the module 3.3V**; the other ports give 5V.

***

## 3. Which Module Goes into Which Port?

| Module type | Examples | Ports it can go into |
| --- | --- | --- |
| Digital output | LED, Buzzer, RGB LED, Temperature-Humidity | 1, 2, 3, 4, 6, 7, 8 |
| Digital input | Button, Motion (PIR), Tilt and Shock | 1, 2, 3, 4, 5, 6, 7, 8, 9 |
| Dual-signal digital | Ultrasonic distance | 3, 4, 6, 7, 8 |
| Analog | Light (LDR), Potentiometer, Soil moisture, Water level | 5, 6, 7, 8, 9 (5, 8, 9 when Wi-Fi is on) |
| Two analog | Joystick, Line tracking | 6, 7, 8 (8 when Wi-Fi is on) |
| I2C | LCD screen | 10 |

If you set up a module on a port of the wrong type, the Pinoo SDK gives you an error when the code is compiled.

***

## 4. Built-in Parts

| Part | Pin | How to use it in code |
| --- | --- | --- |
| User LED | D13 | `PINOO_INTERNAL_LED` |
| RGB LED (2, NeoPixel) | D13 | `PINOO_INTERNAL_RGB` (LED 0 is RGB1, LED 1 is RGB2) |
| Infrared (IR) receiver | D12 | `PINOO_INTERNAL_IR` |

!!! warning "The user LED and the RGB LEDs share a pin"
    The user LED and the two RGB LEDs (marked RGB D13.1 and D13.2 on the board) are all connected to pin D13. Don't use `Pinoo_Led(PINOO_INTERNAL_LED)` and `Pinoo_RgbLed` in the same program: switching the LED on and off corrupts the data going to the RGB LEDs. If you use the RGB LEDs, use only `Pinoo_RgbLed`.

The Pinoo ESP32 **has no built-in buzzer, built-in button or built-in light sensor.** For sound, you can plug a Buzzer module into a port.

***

## 5. Motor Outputs

The L293D motor driver on the board can drive two DC motors or one stepper motor.

| Output | Pins | How to use it in code |
| --- | --- | --- |
| Motor 1 | D0, D2 | `Pinoo_DcMotor` |
| Motor 2 | D4, D15 | `Pinoo_DcMotor` |
| Stepper motor | D0, D2, D15, D4 (both motor outputs, coil order as on the board label) | `Pinoo_Stepper` |

Because the stepper motor uses both DC motor outputs together, they can't be used at the same time.

***

## 6. Make Sure You Chose the Right Board

Before uploading code in Arduino IDE, **Tools > Board > Pinoo ESP32 Boards > Pinoo ESP32** must be selected. For the setup, see the [4. Install Arduino IDE](../quick-start/install.md) page.

***

## Next Step

* [What Is the Pinoo ESP32 Board?](what-is-pinoo-esp32.md)
* [Using the Modules](../modules/led.md)

---
icon: material/developer-board
---

# 1. Meet Your Board

First, let's take a close look at your board. Put it on the table **so you can read the writing on it**. Compare it with the picture below.

![Pinoo ESP32 board](../assets/pinoo-esp32-v1-2.png){ width="460" }
/// caption
Pinoo ESP32 board (Shield V1.2)
///

## What's on the board?

| | Part | What does it do? |
| --- | --- | --- |
| :material-chip: | **ESP32 (the gold square in the middle)** | The brain of the board. It runs the code you write. It also has Wi-Fi and Bluetooth inside, so it can connect to the internet. |
| :material-usb-port: | **micro-USB port** | The small socket under the ESP32. You'll connect the board to the computer **through this port**. Code is uploaded here, and the board also gets its power from here. |
| :material-numeric-1-box-multiple: | **10 colored ports** | The numbered sockets on two edges of the board. You plug modules into them with a cable. |
| :material-palette: | **2 color lights (RGB LEDs)** | Two small lights marked "RGB" at the top of the board. They can light up in any color you like. Your first code will light them. |
| :material-led-on: | **User LED** | A small light marked "USER LED" in the top corner. |
| :material-remote: | **Infrared receiver (IR)** | Reads signals from a remote control, just like a TV. |
| :material-engine: | **Motor outputs** | The white sockets at the top. You can plug in motors and build a car. |
| :material-gesture-tap-button: | **BOOT and EN buttons** | Two small buttons under the ESP32. EN restarts the board. We'll only use BOOT if code won't upload. |

## What do the colored ports tell you?

Each port has a **number** and **colors** on it. The colors tell you which modules can be plugged into that port:

| Color | Meaning | Example modules |
| --- | --- | --- |
| <span class="pinoo-renk" style="background:#8a1538"></span> **Purple** | **Digital**: on or off, just two states | LED, button, buzzer, motion sensor |
| <span class="pinoo-renk" style="background:#8a1538"></span> **Purple** and <span class="pinoo-renk" style="background:#2e9e3e"></span> **green** | **Digital with two signals** | Ultrasonic distance sensor |
| <span class="pinoo-renk" style="background:#e02020"></span> **Red** | **Analog**: the value changes gradually | Light sensor, potentiometer, soil moisture |
| <span class="pinoo-renk" style="background:#e02020"></span> **Red** and <span class="pinoo-renk" style="background:#f4d000"></span> **yellow** | **Two analog**: reads two values at once | Joystick, line tracking |
| <span class="pinoo-renk" style="background:#e02020"></span> **Red** and <span class="pinoo-renk" style="background:#ffffff;border:1px solid #999"></span> **white** | **I2C**: smart modules such as screens | LCD screen (Port 10) |

The modules have the same colored labels. **If every color on the module's label is also on the port**, the module fits that port. For example, the joystick's label is red-yellow, so it goes into Port 6, 7 or 8, which have both red and yellow.

!!! example "Easy to remember"

    **Purple = on/off jobs** (turn on a light, press a button). **Red = measuring jobs** (how bright, how moist).

!!! warning "Watch out for Port 5 and Port 9"

    These two ports **can only read**. You can plug in a button or a sensor, but **modules that need the board to send them power, such as an LED or a buzzer, won't work here**. If you want to light something up, pick another port.

For the full list of ports, see the [Pinoo ESP32 Board Map](../basics/board-map.md) page. That's all you need to know for now!

[:material-arrow-right-circle: Next step: 2. First Code with Blocks](blocks.md){ .md-button .md-button--primary }

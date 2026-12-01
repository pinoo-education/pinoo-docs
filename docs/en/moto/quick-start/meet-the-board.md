---
icon: material/developer-board
---

# 1. Meet Your Board

First, let's take a close look at your board. Put it on the table **so you can read the writing on it**. Compare it with the picture below.

![Pinoo Moto board](../assets/pinoo-moto-etiketli-1.png){ width="460" }
/// caption
Pinoo Moto board (V1.1)
///

## What's on the board?

| | Part | What does it do? |
| --- | --- | --- |
| :material-chip: | **Microcontroller (the black square chip)** | The brain of the board. It runs the code you write. It's the same chip as on the Arduino Uno (ATmega328P). |
| :material-usb-port: | **USB-C port** | The socket in the bottom left corner. You'll connect the board to the computer **through this port**. Code is uploaded here, and the board also gets its power from here. |
| :material-numeric-1-box-multiple: | **4 colored ports** | The numbered sockets on the bottom edge. You plug modules into them with a cable. |
| :material-engine: | **4 motor drivers and white sockets** | The four blocks on the top edge. Each one drives two DC motors or one stepper motor. Motors plug into the white sockets. |
| :material-power-plug: | **VM1 / VM2 power input** | The green screw terminal on the left side. The motors get their power from here (batteries or an adapter). |
| :material-axis-arrow: | **Servo pins** | The row of yellow-red-black pins in the middle. You can plug in up to 16 servos. |
| :material-palette: | **2 color lights (RGB1, RGB2)** | Two small lights on the right edge. They can light up in any color you like. Your first code will light them. |
| :material-volume-high: | **Buzzer** | The black square between the two lights. It makes sounds. |
| :material-bluetooth: | **Bluetooth module** | The blue module in the middle. It lets the board talk to a phone. |

## What do the colored ports tell you?

Each port has a **number** and **colors** on it. The colors tell you which modules can be plugged into that port:

| Port | Color | Meaning | Example modules |
| --- | --- | --- | --- |
| **1 and 2** | <span class="pinoo-renk" style="background:#8a1538"></span> **Purple** and <span class="pinoo-renk" style="background:#2e9e3e"></span> **green** | **Digital**: on or off | LED, button, buzzer, motion sensor, ultrasonic distance sensor |
| **3** | <span class="pinoo-renk" style="background:#e02020"></span> **Red** and <span class="pinoo-renk" style="background:#f4d000"></span> **yellow** | **Analog**: the value changes gradually | Light sensor, potentiometer, soil moisture, joystick |
| **4** | <span class="pinoo-renk" style="background:#e02020"></span> **Red** and <span class="pinoo-renk" style="background:#ffffff;border:1px solid #999"></span> **white** | **I2C**: smart modules such as screens | LCD screen |

The modules have the same colored labels. **If every color on the module's label is also on the port**, the module fits that port.

!!! example "Easy to remember"

    **Purple = on/off jobs** (turn on a light, press a button). **Red = measuring jobs** (how bright, how moist).

For the full list of ports, see the [Pinoo Moto Board Map](../basics/board-map.md) page. That's all you need to know for now!

[:material-arrow-right-circle: Next step: 2. Install Arduino IDE](install.md){ .md-button .md-button--primary }

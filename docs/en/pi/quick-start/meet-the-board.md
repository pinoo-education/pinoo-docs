---
icon: material/developer-board
---

# 1. Meet Your Board

First, let's take a close look at your board and compare it with the diagram below.

![Pinoo Pi board diagram](../assets/pinoo-pi-sema.png)
/// caption
Pinoo Pi (Raspberry Pi HAT) board diagram
///

## What's on the board?

| | Part | What does it do? |
| --- | --- | --- |
| :material-chip: | **RP2040 microcontroller** | The board's own brain. It runs the modules, motors and lights. |
| :material-numeric-1-box-multiple: | **8 colored ports** | The numbered sockets on the edges of the board. You plug modules into them with a cable. |
| :material-power-plug: | **DC power input** | The round socket on the side of the board. The **9V–12V** adapter plugs in here. |
| :material-engine: | **Motor and stepper motor inputs** | The white sockets in the middle. You connect a DC motor or a stepper motor. |
| :material-palette: | **RGB LED** | The color light on the board. |
| :material-volume-high: | **Buzzer** | The round black part on the board. It makes sounds. |
| :material-raspberry-pi: | **GPIO socket** | The long socket underneath. Pinoo Pi plugs into the Raspberry Pi through it. |

## What do the colored ports tell you?

| Port | Color | Meaning | Example modules |
| --- | --- | --- | --- |
| **1 and 2** | <span class="pinoo-renk" style="background:#e02020"></span> **Red** and <span class="pinoo-renk" style="background:#f4d000"></span> **yellow** | **Analog**, two pins: the value changes gradually | Light sensor, potentiometer, soil moisture, joystick |
| **3 and 8** | <span class="pinoo-renk" style="background:#8a1538"></span> **Purple** and <span class="pinoo-renk" style="background:#2e9e3e"></span> **green** | **Digital**, two pins | Ultrasonic distance sensor, LCD screen (Port 8) |
| **4, 5, 6 and 7** | <span class="pinoo-renk" style="background:#8a1538"></span> **Purple** | **Digital**: on or off | LED, button, buzzer, motion sensor |

The modules have the same colored labels. **If every color on the module's label is also on the port**, the module fits that port.

!!! example "Easy to remember"

    **Purple = on/off jobs** (turn on a light, press a button). **Red = measuring jobs** (how bright, how moist).

For more details, see the [Pinoo Pi Board Map](../modules/board-map.md) page.

[:material-arrow-right-circle: Next step: 2. Install Pinoo OS](install-os.md){ .md-button .md-button--primary }

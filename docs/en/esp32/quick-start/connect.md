---
icon: material/usb
---

# 5. Connect the Board

Now we'll connect your board to the computer with the cable and tell Arduino IDE "we're going to work with this board".

![Diagram of connecting the Pinoo ESP32 board to the computer](assets/baglanti-semasi.svg)
/// caption
The small end of the cable goes into the micro-USB port under the ESP32, the big end goes into the computer.
///

<div class="pinoo-steps" markdown>

### Plug in the cable

1. Plug the **small end** of the micro-USB cable into the port right under the ESP32. One side of the plug is flat and the other is slanted. Find the way it goes in easily, without forcing it.
2. Plug the **big end** into a USB port on your computer.

A small light on the board will turn on. That means the board is getting power. :zap:

!!! warning "The right cable matters"

    Some cables only charge and don't carry data. If the board's light is on but the computer can't see the board in the next step, **try another cable**.

### Choose your board

In Arduino IDE, go to **Tools > Board > Pinoo ESP32 Boards > Pinoo ESP32**.

!!! danger "Don't pick the wrong board"

    The list also has other ESP32 boards such as "ESP32 Dev Module". Don't pick those; always choose **Pinoo ESP32**. Otherwise the port names (DOOR1, DOOR2…) won't be recognized.

### Choose the port { #portu-sec }

The **port** is where your board connects to the computer. The computer gives every USB device a name.

Open the **Tools > Port** menu and select your board:

| Computer | What does the port name look like? |
| --- | --- |
| :fontawesome-brands-windows: Windows | Like `COM3` or `COM5` (the number can change) |
| :fontawesome-brands-apple: macOS | `/dev/cu.usbserial-…` or `/dev/cu.SLAB_USBtoUART` |
| :fontawesome-brands-linux: Linux | `/dev/ttyUSB0` |

!!! tip "Which one is my board?"

    If the list has more than one port, unplug the cable and look at the menu again. **The port that disappears is your board.** Plug the cable back in and choose that port.

</div>

You should now see your board's name and port at the top of Arduino IDE:

![The top bar of Arduino IDE](assets/ide-dugmeleri.svg)
/// caption
The top bar of Arduino IDE: (1) Verify, (2) Upload, (3) Board and port, (4) Serial Monitor
///

??? question "The Port menu is empty or grayed out"

    This means your computer can't see the board. Try these in order:

    1. **Try another cable.** This is the most common cause.
    2. Plug the cable into **another USB port** on the computer.
    3. **Install the driver.** Depending on your board's USB chip, you need one of these two drivers. It doesn't hurt to install both:
        * [CP210x driver (Silicon Labs)](https://www.silabs.com/developer-tools/usb-to-uart-bridge-vcp-drivers){ target="_blank" }
        * [CH340 driver (WCH)](https://www.wch-ic.com/downloads/CH341SER_ZIP.html){ target="_blank" }

        Restart the computer after installing.

[:material-arrow-right-circle: Next step: 6. Your First Text Code](first-code.md){ .md-button .md-button--primary }

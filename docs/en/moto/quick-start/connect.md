---
icon: material/usb
---

# 3. Connect the Board

Now we'll connect your board to the computer with the cable and tell Arduino IDE "we're going to work with this board".

<div class="pinoo-steps" markdown>

### Plug in the cable

1. Plug one end of the USB-C cable into the **USB-C port** in the bottom left corner of the board. USB-C has no wrong way up; it goes in either way.
2. Plug the other end into a USB port on your computer.

The **POWER** light on the bottom edge of the board will turn on. That means the board is getting power. :zap:

!!! warning "The right cable matters"

    Some cables only charge and don't carry data. If the board's light is on but the computer can't see the board in the next step, **try another cable**.

### Choose your board

In Arduino IDE, go to **Tools > Board > Pinoo AVR Boards > Pinoo Moto**.

!!! danger "Don't pick the wrong board"

    The list also has other boards such as "Arduino Uno" or "Pinoo ONE". Don't pick those; always choose **Pinoo Moto**. Otherwise the motor outputs (`MOTOR1`…) and the port names (`DOOR1`…) won't be recognized.

### Choose the port { #portu-sec }

The **port** is where your board connects to the computer. The computer gives every USB device a name.

Open the **Tools > Port** menu and select your board:

| Computer | What does the port name look like? |
| --- | --- |
| :fontawesome-brands-windows: Windows | Like `COM3` or `COM5` (the number can change) |
| :fontawesome-brands-apple: macOS | `/dev/cu.usbserial-…` or `/dev/cu.wchusbserial…` |
| :fontawesome-brands-linux: Linux | `/dev/ttyUSB0` |

!!! tip "Which one is my board?"

    If the list has more than one port, unplug the cable and look at the menu again. **The port that disappears is your board.** Plug the cable back in and choose that port.

</div>

??? question "The Port menu is empty or grayed out"

    This means your computer can't see the board. Try these in order:

    1. **Try another cable.** This is the most common cause.
    2. Plug the cable into **another USB port** on the computer.
    3. **Install the driver.** Pinoo Moto's USB chip needs the CH340 driver: [CH340 driver (WCH)](https://www.wch-ic.com/downloads/CH341SER_ZIP.html){ target="_blank" }. Restart the computer after installing.

[:material-arrow-right-circle: Next step: 4. Your First Code](first-code.md){ .md-button .md-button--primary }

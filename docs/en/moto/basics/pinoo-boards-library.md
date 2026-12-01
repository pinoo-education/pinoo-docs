---
icon: material/package-variant
---

# What Is the Pinoo Boards Library? How Do You Install and Use It?

The **Pinoo Boards** library is the official board package that lets the Arduino IDE recognize our Pinoo Shield, Pinoo ONE, Pinoo Bricky and Pinoo Moto boards, match their pin maps automatically and install the board files they need.

Once this package is installed in the Arduino IDE, you can easily choose your Pinoo board from the Arduino IDE's board manager and start coding your projects with text.

***

### Installation Steps

<div class="pinoo-steps" markdown>

### Download and Install the Arduino IDE

Go to Arduino's official download page and download the latest stable version. For a quick setup, if you use Windows choose "Windows Win 10 and newer, 64 bits"; if you use macOS, download the Apple Silicon or Intel version that matches your computer: [Official Arduino Software Download Page](https://www.arduino.cc/en/software)

Run the installer you downloaded and follow the steps, accepting the license agreements. If driver installation warnings appear, be sure to allow them.

!!! warning "Watch out"

    **CH340 Drivers:** Pinoo boards usually use a CH340 USB-to-serial converter chip to talk to the computer. If your operating system doesn't install the CH340 driver automatically, the COM port may not show up when you plug your board into the computer. In that case, you may need to install the CH340 driver yourself. [Click here](https://www.wch-ic.com/downloads/ch341ser_zip.html) to download the CH340 driver.

### Add the Pinoo Board Manager URLs

Start the Arduino IDE. The first time it opens, wait for the necessary libraries and basic board packages to download automatically. Then:

1. Open the **File** -> **Preferences** menu.
2. Go to the **Additional Boards Manager URLs** field.
3. Paste all three URLs below into the box (each one on a new line):

```url
https://arduino.esp8266.com/stable/package_esp8266com_index.json
https://espressif.github.io/arduino-esp32/package_esp32_index.json
https://raw.githubusercontent.com/mobilitysoftware/pinoo_boards_arduino/main/package_pinoo_index.json
```

4. Click the **OK** button to close the window.

!!! info "Info"

    To add more than one URL, click the small window icon (text editing area) on the far right of the box. Then you can add each URL on its own new line, one under the other.

### Install the Pinoo Board Packages

After adding the URLs, we need to download the board definitions:

1. Click the **Tools** -> **Board** -> **Boards Manager...** menu (or click the board icon in the left side bar).
2. Type **Pinoo** in the search box.
3. Find the **Pinoo AVR Boards** package that appears and click the **Install** button. The Pinoo Moto only needs this package.

!!! info "Info"

    If you also use other Pinoo boards, you can install the **Pinoo ESP32 Boards** (for the Pinoo ESP32) and **Pinoo ESP8266 Boards** (for the ESP-01 module plugged into the Pinoo Moto) packages too. For IoT connection, see the [How Do You Use Pinoo Moto with iot.pinoo.io?](../iot/use-with-iot-pinoo-io.md) page.

### Choose Your Board and Port

When the installation is finished, connect your board to the computer with a USB cable and follow these steps in the Arduino IDE:

1. Under **Tools** -> **Board** -> **Pinoo**, choose the board you are using (e.g. _Pinoo Moto_, _Pinoo ONE_, _Pinoo ESP32_, etc.).
2. From the **Tools** -> **Port** menu, choose the COM port your board is connected to (e.g. _COM3_, _COM4_, or _wchusbserial..._ on macOS).

Once you've made your choices, you're ready to upload code!

!!! warning "Watch out"

    For the Pinoo Moto, you must choose **Pinoo Moto** as the board. If you choose a general "Arduino Uno", the code won't compile (`Pinoo.h: No such file or directory`). If you choose **Pinoo ONE**, the code compiles, but the SDK thinks the board is a Pinoo ONE and the motor channels won't work.

</div>

***

### Installation and Driver Troubleshooting Guide

If your board doesn't show up in the port list when you connect it to the computer with a USB cable, or the package doesn't appear in the board manager, check the steps below:

1. **Check the Cable:** Make sure the cable you're using is a **data cable**, not just a charging cable.
2. **Device Manager:** Open your computer's Device Manager and check whether your board is recognized under **Ports (COM & LPT)**. If there's a yellow exclamation mark or the device doesn't show up, install the CH340 driver yourself. [CH340 Driver Download Page](https://www.wch-ic.com/downloads/ch341ser_zip.html)
3. **Internet Connection:** If no package appears when you search for "Pinoo" in the Boards Manager, make sure you copied the Additional Boards Manager URL completely and that your internet connection is working.

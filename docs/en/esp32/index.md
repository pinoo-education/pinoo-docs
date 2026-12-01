---
icon: material/hand-wave
---

# Welcome

Welcome to the Pinoo ESP32 Docs. Here you will find setup guides, module examples and IoT projects for the Pinoo ESP32 board, along with how to use the iot.pinoo.io platform.

![Pinoo ESP32 board](assets/pinoo-esp32-v1-2.png){ width="420" loading=lazy }

!!! tip "Just getting started?"

    Follow the [Quick Start Guide](quick-start/index.md). It walks you through setup, connecting the board and your first code, step by step and with pictures. The steps below are a short summary for those who have already done the setup.

<div class="pinoo-steps" markdown>

### Installing Arduino IDE

To program the Pinoo ESP32 board with text code, you need to install the Arduino IDE software on your computer.

1. Visit the [official Arduino website](https://www.arduino.cc/en/software){ target="_blank" }.
2. Download the latest stable version for your operating system (Windows, macOS, Linux).
3. Run the installer you downloaded and follow the on-screen instructions to finish.

* [4. Install Arduino IDE](quick-start/install.md)

### Installing the ESP32 and Pinoo Board Packages

Arduino IDE needs two board packages to recognize the Pinoo ESP32 board: Espressif's ESP32 package and the Pinoo board package.

1. Open Arduino IDE and go to **File > Preferences**.
2. Paste these two addresses on separate lines in the **Additional Boards Manager URLs** box, then press **OK**:

    ```text
    https://espressif.github.io/arduino-esp32/package_esp32_index.json
    https://raw.githubusercontent.com/mobilitysoftware/pinoo_boards_arduino/main/package_pinoo_index.json
    ```

3. Open **Tools > Board > Boards Manager...**.
4. Type `esp32` in the search bar and install **esp32 by Espressif Systems**.
5. Type `Pinoo` in the search bar and install **Pinoo ESP32 Boards**.

* [4. Install Arduino IDE (step by step, with pictures)](quick-start/install.md)

### Installing the USB Driver

For your computer to recognize the board and upload code to it, the USB driver of the ESP32 module (CP210x or CH340) must be installed.

1. Connect your board to the computer with a micro-USB cable.
2. If the computer does not recognize the board automatically, download and install the [CP210x](https://www.silabs.com/developer-tools/usb-to-uart-bridge-vcp-drivers){ target="_blank" } or [CH340](https://www.wch-ic.com/downloads/CH341SER_ZIP.html){ target="_blank" } driver.
3. When the installation is done, you should see the board's port (for example `COM3` or `/dev/ttyUSB0`) under **Tools > Port** in Arduino IDE.

* [5. Connect the Board](quick-start/connect.md)

### Uploading the Test Code

To make sure everything works, let's upload a simple test code that runs the built-in components on the board.

1. Select **Tools > Board > Pinoo ESP32 Boards > Pinoo ESP32**.
2. Under **Tools > Port**, select the port your board is connected to.
3. Open the **File > Examples > Pinoo Modules > Pinoo\_ESP32 > Internal\_Components** example and press **Upload**.

!!! warning "Careful"

    Before uploading, make sure **Tools > Board > Pinoo ESP32 Boards > Pinoo ESP32** is selected. If you choose another board such as "ESP32 Dev Module", the code will not compile and you will get the error `Pinoo.h: No such file or directory`, because the Pinoo library is only visible when a Pinoo board is selected.

* [6. Your First Text Code](quick-start/first-code.md)

### See what you can do

Congratulations! You finished the setup and uploaded your first code to the Pinoo ESP32. Now it's time to discover what this board can do.

* **Wi-Fi and Bluetooth:** The ESP32 at the heart of the board can connect to the internet and talk to your phone over Bluetooth. You can watch and control your projects from anywhere in the world through iot.pinoo.io.
* **10 colored ports:** Plug Pinoo modules into the RJ11 ports and have them running in seconds, with no soldering or messy wiring. The port colors show which module goes where.
* **Motor driver:** With the motor driver on the board, you can drive two DC motors or one stepper motor directly.
* **Built-in components:** Two RGB lights and an infrared (IR) receiver come ready on the board. No extra module is needed for remote-controlled projects.

Move on to the next step to explore the board's port map, how to use the modules and ready-made IoT projects.

* [What Is the Pinoo ESP32 Board?](basics/what-is-pinoo-esp32.md)
* [Pinoo ESP32 Board Map](basics/board-map.md)
* [Using the Modules](modules/led.md)
* [Wi-Fi Setup (Provisioning)](iot-projects/wifi-provisioning.md)
* [IoT Projects](iot-projects/button-iot.md)
* [IoT Pinoo (iot.pinoo.io) Docs](../iot/index.md)

</div>

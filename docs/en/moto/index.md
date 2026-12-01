---
icon: material/hand-wave
---

# Welcome

Welcome to Pinoo Moto Docs. From here, you can reach projects, information and usage guides made for the Pinoo Moto board.

<div class="pinoo-steps" markdown>

### Installing the Arduino IDE

To code the Pinoo Moto board with text, you need to install the Arduino IDE software on your computer.

1. Visit the [official Arduino website](https://www.arduino.cc/en/software).
2. Download the latest stable version for your operating system (Windows, macOS, Linux).
3. Run the installer you downloaded, follow the instructions on the screen and finish the installation.

* [What Is the Arduino IDE? How Do You Use It?](basics/arduino-ide.md)

### Installing the Pinoo Boards Library

For the Arduino IDE to recognize the Pinoo board family, we need to add the board library (board manager).

1. Open the Arduino IDE app. Go to the File > Preferences menu.
2. Paste the URL of the Pinoo board package into the Additional Boards Manager URLs field and click 'OK'.
3. Follow Tools > Board > Boards Manager....
4. Type `Pinoo` in the search bar and install the board package that appears by pressing the Install button.

* [What Is the Pinoo Boards Library? How Do You Install and Use It?](basics/pinoo-boards-library.md)

### Installing the Pinoo Moto Driver

For your computer to recognize your Pinoo Moto board and upload code to it, the USB communication driver (CH340 or CP2102) must be installed.

1. Connect your board to your computer with a USB cable.
2. If your computer doesn't recognize the board automatically, download and install the latest CH340 or CP2102 driver for your operating system.
3. After the installation, you should be able to see the COM port your board is connected to (for example COM3 or `/dev/ttyUSB0`) in the Tools > Port menu of the Arduino IDE.

### Uploading the Test Code to the Board

To make sure everything works, let's upload a simple test code that uses the built-in parts on the board.

1. Open the Arduino IDE and choose the Pinoo Moto board from the Tools > Board menu.
2. Make sure you've chosen the port your board is connected to under Tools > Port.
3. Choose the File > Examples > Pinoo Modules > Pinoo\_Moto > Internal\_Components example, then press the Upload button.

!!! warning "Watch out"

    Before uploading the code, make sure **Tools > Board > Pinoo AVR Boards > Pinoo Moto** is selected. If you choose "Arduino Uno", the code won't compile and you'll get the error `Pinoo.h: No such file or directory`, because the Pinoo library only shows up when a Pinoo board is selected. If that happens, change the board to **Pinoo Moto**.

### See what you can do

Congratulations! You've finished the setup steps and uploaded your first code to the Pinoo Moto. Now it's time to explore what this powerful board can do.

* Lots of Motor Support: With the 4 powerful motor drivers on your board, you can control DC motors, servo motors or stepper motors at the same time and build advanced robotics projects.
* Easy RJ11: Without soldering or messing with complicated wiring, you can plug Pinoo sensor modules into the RJ11 ports and get them working in seconds.
* Wireless Control: Using the built-in and external Bluetooth/Wi-Fi slots, you can control your projects from a distance through mobile apps and the internet.

Go on to the next step to explore ready-made project templates and how to use the sensor and motor library functions in detail!

* [Pinoo Moto Board Map](basics/board-map.md)
* [Motor Channel Map](motors/channel-map.md)
* [Using the Built-in Parts](onboard/buzzer.md)
* [Using the Modules](modules/led.md)
* [What Is IoT?](iot/what-is-iot.md)
* [What Is iot.pinoo.io?](iot/what-is-iot-pinoo-io.md)
* [How Do You Use Pinoo Moto with iot.pinoo.io?](iot/use-with-iot-pinoo-io.md)
* [Troubleshooting](troubleshooting.md)

</div>

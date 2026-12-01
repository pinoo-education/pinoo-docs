---
icon: material/download
---

# How Do You Install Pinoo OS?

### Installing Pinoo OS

On this page, you'll write Pinoo OS to a microSD card and install it on the Raspberry Pi.

It's fine if this is your first time. Just follow the steps in order.

### Get ready before you start

* Raspberry Pi 5
* microSD card
* Card reader
* Computer
* Raspberry Pi Imager

!!! info "Good to know"

    It's best to use a microSD card of at least `16 GB`.

### Terms on this page

* **Image file** — An operating system file that's ready to install.
* **microSD card** — The memory card the operating system will be installed on.
* **Writing** — Copying the system onto the memory card so it can be installed.

<div class="pinoo-steps" markdown>

### Download Raspberry Pi Imager

<a href="https://www.raspberrypi.com/software/" class="button primary" data-icon="download">Download Raspberry Pi Imager</a>

Install the program on your computer. You'll use it in a moment to prepare the card.

### Download the Pinoo OS file

<a href="https://dev.proteales.com.tr/pinoo/2026-05-06-pinooos-2026-arm64.zip" class="button primary" data-icon="download">Download the Pinoo OS Image</a>

Save the file somewhere on your computer where you can find it easily.

### Plug the microSD card into the computer

Connect the card to the computer with the card reader. The installation will be done on this card.

### Choose the image file

Open Raspberry Pi Imager.

Then follow these steps:

1. In the **Device** section, choose **Raspberry Pi 5**.
2. In the **OS** section, open the **Use Custom** option.
3. Choose the Pinoo OS file you downloaded.
4. Click the **Next** button.

### Choose the microSD card and write

Choose the right microSD card from the list. Then click the **WRITE** button.

!!! warning "Watch out"

    This deletes all the data on the card. Make sure you chose the right card.

### Put the card into the Raspberry Pi

When writing is finished, take the card out. Then follow these steps:

1. Put the microSD card into the Raspberry Pi.
2. Place the Pinoo Pi board on the GPIO pins.
3. Connect the power.
4. When the device turns on, complete the first settings.

</div>

### What happens when the installation is done?

Pinoo OS starts up. The tools that work with Pinoo are ready to use.

After that, you can do the IoT activation and start using Pinoo OS.

* [How Do You Do the IoT Activation with Pinoo OS?](../iot/iot-activation.md)


---
icon: material/download
---

# 2. Install Pinoo OS

A Raspberry Pi needs an operating system to work. We'll use **Pinoo OS**: Pinoo Studio, Arduino IDE and the Pinoo tools come ready inside it.

You'll do this step **on another computer**. You'll write Pinoo OS to the microSD card, then put the card into the Raspberry Pi. You only do this **once**.

<div class="pinoo-steps" markdown>

### Download and install Raspberry Pi Imager

Download **Raspberry Pi Imager** from [raspberrypi.com/software](https://www.raspberrypi.com/software/){ target="_blank" } and install it on your computer. This program writes the operating system to the microSD card.

### Download Pinoo OS

Download the file from the [Download the Pinoo OS Image](https://dev.proteales.com.tr/pinoo/2026-05-06-pinooos-2026-arm64.zip){ target="_blank" } link and save it somewhere easy to find.

### Plug the microSD card into the computer

Connect the card to your computer with the card reader.

### Choose Pinoo OS in Imager

Open Raspberry Pi Imager and follow these steps:

1. In the **Device** section, choose **Raspberry Pi 5**.
2. In the **OS** section, choose **Use Custom** and select the Pinoo OS file you downloaded.
3. Click **Next**.

### Write

Choose the **right microSD card** from the list and click **WRITE**. Writing takes a few minutes.

!!! warning "Careful"
    This deletes everything on the card. Make sure you choose the right card.

</div>

When writing is done, remove the microSD card from the computer.

For a more detailed explanation, see the [How Do You Install Pinoo OS?](../basics/install-pinoo-os.md) and [What Is Raspberry Pi Imager?](../basics/raspberry-pi-imager.md) pages.

[:material-arrow-right-circle: Next step: 3. Plug In and Start](first-start.md){ .md-button .md-button--primary }

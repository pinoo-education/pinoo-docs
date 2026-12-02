---
icon: material/power
---

# 3. Plug In and Start

Now we'll put everything together and turn on the Raspberry Pi for the first time.

!!! warning "Keep the power off while plugging in"
    When you plug in or remove Pinoo Pi, the power of both the Raspberry Pi and Pinoo Pi must be **off**.

<div class="pinoo-steps" markdown>

### Insert the microSD card

Insert the microSD card you wrote Pinoo OS to into the card slot under the Raspberry Pi.

### Plug Pinoo Pi into the Raspberry Pi

Line up the long socket under Pinoo Pi with the Raspberry Pi's **GPIO pins** and press it on slowly and evenly. The pins must not bend, and all of them must go into the socket.

### Connect the screen, keyboard and mouse

Plug the screen into the Raspberry Pi's HDMI port, and the keyboard and mouse into the USB ports.

### Connect the power

Plug the **9V–12V DC** adapter into Pinoo Pi's **DC power input**. For details, see the [What Is the DC Input? How Do You Use It?](../onboard/dc-input.md) page.

This adapter **also powers the Raspberry Pi 5**, so you don't need a separate USB-C power cable for the Raspberry Pi.

### First start

The Raspberry Pi turns on and Pinoo OS loads. On the first start, the **Pinoo OS Setup** tool opens. You will see its steps below, in order.

</div>

## Pinoo OS Setup

The setup tool that opens on the first start gets your board ready to use. Follow the order on the screen. The screenshots show the Turkish interface; the buttons use the language you choose.

<div class="pinoo-steps" markdown>

### Choose your language

Click **Türkçe**, **English** or **Français**.

![Language selection screen: Türkçe, English, Français](../assets/pi-kurulum-01-dil-secimi.png){ width="420" loading=lazy }

### Click Start

The tool shows the steps it will go through: region and language, user account, internet connection, device activation and software updates. The internet and activation are only needed for the **Pinoo IoT Platform**. If you have no internet, you can still finish the setup.

![Pinoo OS Setup welcome screen](../assets/pi-kurulum-02-kurulum-araci.png){ width="420" loading=lazy }

### Create your user account

Type a user name and a password. Enter the password twice, and write it down somewhere. Then click the next button.

![Create user account screen (Turkish interface)](../assets/pi-kurulum-03-kullanici-hesabi.png){ width="420" loading=lazy }

### Connect to the internet

If you have no cable connection, click the connect-with-Wi-Fi button. If you have no internet, you can continue without it.

![Internet connection screen (Turkish interface)](../assets/pi-kurulum-04-internet-baglantisi.png){ width="420" loading=lazy }

Choose your Wi-Fi network from the list and click connect.

![Choose Wi-Fi network screen (Turkish interface)](../assets/pi-kurulum-05-wifi-agi-sec.png){ width="420" loading=lazy }

Type the network's password and click connect again.

![Wi-Fi password screen (Turkish interface)](../assets/pi-kurulum-06-wifi-sifresi.png){ width="420" loading=lazy }

### Check for updates

If you click the check-for-updates button, the system updates itself. This can take a while. If you don't want that, click skip.

![Software updates screen (Turkish interface)](../assets/pi-kurulum-07-yazilim-guncellemeleri.png){ width="420" loading=lazy }

</div>

## Pinoo Welcome

When Pinoo OS starts, the **Pinoo Welcome** screen appears. From here you can quickly open Pinoo Studio, Arduino IDE and the other tools. Details: [What Is Pinoo Welcome?](../basics/pinoo-welcome.md)

![Pinoo Welcome home screen (Turkish interface)](../assets/pi-welcome-giris.png){ width="560" loading=lazy }

On the **home** tab you can see the **activation** and **internet** status.

## The Pinoo Pi Hat panel

On the right side of the desktop you see the **Pinoo Pi Hat** panel. It shows the board's 8 ports and what is on each one. An empty port says **empty** (*boş*). The colors tell the type of the port: **analog**, **digital** and **ultrasonic / I2C**. With the **Pinoo Studio** button at the bottom of the panel you can open the block editor.

![Pinoo Pi Hat status panel (Turkish interface)](../assets/pi-hat-durum-paneli.png){ width="240" loading=lazy }

!!! tip "IoT activation"
    During the first setup you can do the **IoT activation** with your email address. Then you can see Pinoo Pi's data on iot.pinoo.io. Steps: [How Do You Do the IoT Activation with Pinoo OS?](../iot/iot-activation.md)

[:material-arrow-right-circle: Next step: 4. First Code with Pinoo Studio](first-code-studio.md){ .md-button .md-button--primary }

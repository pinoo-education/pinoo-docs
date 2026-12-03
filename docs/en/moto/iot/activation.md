---
icon: material/shield-check-outline
---

# Pinoo Moto Activation

### What is activation?

Activation **links your Pinoo Moto to your iot.pinoo.io account**. The **Pinoo Control Center** app does it for you:

* It reads the board's serial number,
* It links the board to your email address and creates your device on iot.pinoo.io,
* It writes the device **token** to the board.

After activation you do not need to copy and paste the token. The ESP-01 module gets the token from Pinoo Moto by itself.

!!! info "Activation uses Bluetooth"
    The app connects to the board through Pinoo Moto's **built-in Bluetooth module (JDY-23)**. Wi-Fi is not used for activation; Wi-Fi is only for sending data to iot.pinoo.io.

### What do you need?

* Pinoo Moto and a USB cable
* A phone or computer with Bluetooth
* **Pinoo Control Center**: the phone app, or the [web version](https://pinoo-education.github.io/pinoo-control-center/) in **Chrome** or **Edge** on a computer (Firefox and Safari do not support Bluetooth in the browser)
* An email address whose messages you can read

<div class="pinoo-steps" markdown>

### Upload the software to the board

In the Arduino IDE, open **File > Examples > Pinoo > Pinoo\_Moto > ThingsBoard\_ESP01 > PinooMoto\_ThingsBoard\_Client** and upload it to Pinoo Moto. The full code and its explanation are on the [Show Data on iot.pinoo.io](show-data-on-iot-pinoo-io.md) page.

!!! warning "Warning"
    **Remove the ESP-01 module from its socket** while uploading over USB. Put it back when the upload is done.

### Open Pinoo Control Center

On the app's home page, tap **Board Activation**. At "Which board are you activating?" choose **Pinoo Moto** and press **Continue**.

### Connect to the board

Power on Pinoo Moto. Press **Choose board**. The board shows up in the list as **JDY-23**; choose it.

Once connected, the app shows the board's **serial number**. Press **Continue**.

### Enter your email address

Type your email address and press **Send code**. A 6-digit verification code is sent to this address. If it does not arrive, check your spam folder.

### Enter the code

Type the 6-digit code and press **Activate**. If the code expires, you can ask for a new one with **Send a new code**.

### The token is written to the board

The app saves the token to Pinoo Moto. **Do not power off the board** meanwhile. When you see "The board is linked to ... and the token is written to the board", activation is complete.

</div>

### After activation

1. The ESP-01 module must have **ESP01\_ThingsBoard\_Firmware** installed. How to install it is on the [Using It with iot.pinoo.io](use-with-iot-pinoo-io.md) page.
2. Plug the ESP-01 into Pinoo Moto and power on the board. Pinoo Moto sends the token to the ESP-01 by itself.
3. On first start the ESP-01 enters Wi-Fi setup mode. Connect your phone to the **Pinoo\_Moto\_IoT\_XXXX** network, choose your home Wi-Fi on the page that opens and type its password. **Leave the token box empty.**
4. Log in to [iot.pinoo.io](https://iot.pinoo.io) with the email you used for activation. Your login details are sent to your email. On the **Assets > Devices** page (*Varlıklar > Cihazlar* in the Turkish interface), the **Status** column of your board should say **Active**.

### What does the light mean?

With PinooMoto\_ThingsBoard\_Client installed, Pinoo Moto's RGB light shows the ESP-01 status:

| Light | Meaning |
|---|---|
| **Orange** | The ESP-01 is in Wi-Fi setup mode. Connect your phone to the `Pinoo_Moto_IoT_XXXX` network and set up Wi-Fi. |
| **Green blinking** | Connected to iot.pinoo.io. |
| **Red blinking** | Could not connect, or the connection dropped. Check your Wi-Fi and internet connection. |
| **Purple** | There is no token on the board. Activate the board. |

### Troubleshooting

| Problem | What to do |
|---|---|
| **JDY-23** is not in the list | Make sure the board is powered on. If another phone or computer is connected to the board, disconnect it. In a browser, use Chrome or Edge. |
| "The board did not send its serial number" | PinooMoto\_ThingsBoard\_Client may not be installed. Repeat step 1. |
| "This board belongs to another account" | The board was activated with another email before. If you choose **Yes, move it**, the old account link and the old token stop working. |
| "This email is already linked to another board" | Each email is linked to one board. Try another email address. |
| The device shows **Inactive** on the dashboard | Check that the ESP-01 is plugged in, that ESP01\_ThingsBoard\_Firmware is up to date and that Wi-Fi is set up. Look at the light color. |

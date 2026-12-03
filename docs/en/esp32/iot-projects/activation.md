---
icon: material/shield-check-outline
---

# Pinoo ESP32 Activation

### What is activation?

Activation **links your Pinoo ESP32 to your iot.pinoo.io account**. The **Pinoo Control Center** app does it for you:

* It reads the board's serial number,
* It links the board to your email address and creates your device on iot.pinoo.io,
* It writes the device **token** to the board's memory.

After activation the IoT examples read the token from the board's memory by themselves. You do not need to copy and paste the token.

!!! info "Activation uses Bluetooth"
    The app connects to the board through the ESP32's **built-in Bluetooth**. Wi-Fi is not used for activation; Wi-Fi is only for sending data to iot.pinoo.io.

### What do you need?

* Pinoo ESP32 and a USB cable
* Arduino IDE with the Pinoo board package
* A phone or computer with Bluetooth
* **Pinoo Control Center**: the phone app, or the [web version](https://pinoo-education.github.io/pinoo-control-center/) in **Chrome** or **Edge** on a computer (Firefox and Safari do not support Bluetooth in the browser)
* An email address whose messages you can read

<div class="pinoo-steps" markdown>

### Upload the activation software

In the Arduino IDE, open **File > Examples > Pinoo Modules > Pinoo\_ESP32 > PCC\_Activation** and upload it to the board. The full code is at the end of this page.

When the upload is done, open the **Serial Monitor** at 115200 baud to see the board's serial number and Bluetooth name.

### Open Pinoo Control Center

On the app's home page, tap **Board Activation**. At "Which board are you activating?" choose **Pinoo ESP32** and press **Continue**.

### Connect to the board

Press **Choose board**. The board shows up in the list as **Pinoo-XXXX** (XXXX is the last 4 characters of the serial number); choose it.

Once connected, the app shows the board's **serial number**. Press **Continue**.

### Enter your email address

Type your email address and press **Send code**. A 6-digit verification code is sent to this address. If it does not arrive, check your spam folder.

### Enter the code

Type the 6-digit code and press **Activate**. If the code expires, you can ask for a new one with **Send a new code**.

### The token is written to the board

The app saves the token to the board. **Do not power off the board** meanwhile. When you see "The board is linked to ... and the token is written to the board", activation is complete.

</div>

### After activation

1. Upload the **IoT\_Provisioning** example from the [Wi-Fi Setup (Provisioning)](wifi-provisioning.md) page, or the ThingsBoard example. The token stays in the board's memory even when you upload new software.
2. On the Wi-Fi setup page, choose your home Wi-Fi and type its password. **Leave the token box empty.**
3. Log in to [iot.pinoo.io](https://iot.pinoo.io) with the email you used for activation. Your login details are sent to your email. On the **Assets > Devices** page (*Varlıklar > Cihazlar* in the Turkish interface), the **Status** column of your board should say **Active**.

### Troubleshooting

| Problem | What to do |
|---|---|
| **Pinoo-XXXX** is not in the list | Check that PCC\_Activation is installed. Make sure the board is powered over USB. In a browser, use Chrome or Edge. |
| "The board did not send its serial number" | PCC\_Activation may not be installed. Repeat step 1. |
| "This board belongs to another account" | The board was activated with another email before. If you choose **Yes, move it**, the old account link and the old token stop working. |
| "This email is already linked to another board" | Each email is linked to one board. Try another email address. |
| The device shows **Inactive** on the dashboard | Make sure you uploaded the IoT example and set up Wi-Fi. Read the messages in the Serial Monitor. |

### Activation code

??? example "PCC_Activation.ino (full code)"

    ```arduino title="PCC_Activation.ino"
    /**
     * @file PCC_Activation.ino
     * @brief Pinoo ESP32 — board activation with the Pinoo Control Center (PCC) app.
     *
     * Board activation with the Pinoo Control Center app over Bluetooth: the app reads
     * the board serial, links the board to your account and writes the iot.pinoo.io
     * device token to the board. Then upload IoT_Provisioning or ThingsBoard.
     *
     * The board shows up as "Pinoo-XXXX". BLE service: Nordic UART (6E400001-...).
     * Commands end with '#':
     *   Z#         -> Z<serial>#    serial = eFuse MAC, 12 uppercase hex
     *   K<token>#  -> KOK# / KERR#  writes the token to flash (NVS)
     *   K?#        -> K1# / K0#     is there a token on the board
     *
     * The token is written to two places:
     *   a) Preferences "pinoo" / "iot_token" (read by the ThingsBoard example)
     *   b) the SmartProv "iot_token" field (read by the IoT_Provisioning example)
     */

    #include <Arduino.h>
    #include <BLE.h>
    #include <Preferences.h>

    BLEStream ble;
    String gelen;
    String seri;

    String seriNumarasi() {
      uint64_t mac = ESP.getEfuseMac();  // byte order: first byte is in the lowest 8 bits
      char buf[13];
      for (int i = 0; i < 6; i++) {
        sprintf(buf + i * 2, "%02X", (uint8_t)(mac >> (8 * i)));
      }
      buf[12] = '\0';
      return String(buf);
    }

    // ------------------------------------------------------------------ token

    bool smartProvAlaninaYaz(const String& token) {
      // SmartProv fields live in the "smartprov" namespace as fk<i>/fv<i>/ff<i> (at most 4).
      Preferences p;
      if (!p.begin("smartprov", false)) return false;
      int yuva = -1;
      for (int i = 0; i < 4 && yuva < 0; i++) {
        String k = "fk" + String(i);
        if (p.getBool(("ff" + String(i)).c_str(), false) && p.getString(k.c_str(), "") == "iot_token") yuva = i;
      }
      for (int i = 0; i < 4 && yuva < 0; i++) {
        if (!p.getBool(("ff" + String(i)).c_str(), false)) yuva = i;
      }
      bool ok = false;
      if (yuva >= 0) {
        ok = p.putString(("fk" + String(yuva)).c_str(), "iot_token") > 0 &&
             p.putString(("fv" + String(yuva)).c_str(), token) > 0 &&
             p.putBool(("ff" + String(yuva)).c_str(), true) > 0;
      }
      p.end();
      return ok;
    }

    bool tokenYaz(const String& token) {
      if (token.length() == 0 || token.length() > 63) return false;
      Preferences p;
      if (!p.begin("pinoo", false)) return false;
      bool ok = p.putString("iot_token", token) == token.length();
      p.end();
      if (!ok) return false;
      smartProvAlaninaYaz(token);  // the main record is enough if this fails
      Serial.println("Token karta yazildi.");
      return true;
    }

    bool tokenVar() {
      Preferences p;
      if (!p.begin("pinoo", true)) return false;
      bool var = p.getString("iot_token", "").length() > 0;
      p.end();
      return var;
    }

    // ------------------------------------------------------------------ Bluetooth

    void yanitla(const String& s) {
      ble.print(s);
      ble.print('#');
    }

    void komutIsle(const String& k) {
      if (k.length() == 0) return;
      if (k == "Z") {
        yanitla("Z" + seri);
      } else if (k == "K?") {
        yanitla(tokenVar() ? "K1" : "K0");
      } else if (k[0] == 'K') {
        yanitla(tokenYaz(k.substring(1)) ? "KOK" : "KERR");
      }
    }

    // ------------------------------------------------------------------

    void setup() {
      Serial.begin(115200);
      seri = seriNumarasi();
      String ad = "Pinoo-" + seri.substring(8);
      BTStatus st = ble.begin(ad);
      Serial.printf("Pinoo ESP32 aktivasyon. Seri: %s, BLE adi: %s (%s), token: %s\n",
                    seri.c_str(), ad.c_str(), st ? "OK" : st.toString(), tokenVar() ? "var" : "yok");
    }

    void loop() {
      while (ble.available()) {
        char c = (char)ble.read();
        if (c == '#') {
          komutIsle(gelen);
          gelen = "";
        } else if (c == '\n' || c == '\r') {
          gelen = "";
        } else if (gelen.length() < 80) {
          gelen += c;
        }
      }
      delay(2);
    }
    ```

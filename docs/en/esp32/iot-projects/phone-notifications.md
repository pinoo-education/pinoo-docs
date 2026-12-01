---
icon: material/message-text
---

# Let's Send a Notification to Your Phone

## Sending a Notification to Your Phone with Pinoo

> **“The sensor shakes → Pinoo detects it → A notification arrives on your phone”**

***

### Goal of the Project

In this project:

✅ We'll connect a **tilt sensor** (shake sensor) to the Pinoo ESP32 board<br>
✅ When this sensor **detects movement**,<br>
✅ Our board will send this information to the **iot.pinoo.io** platform<br>
✅ And from iot.pinoo.io, **we'll use IFTTT to send a notification to our phone**

***

### What You Need

* 1 **Pinoo ESP32** board
* 1 **Tilt sensor** (a sensor that reacts to movement)
* Connection cables
* A computer with Arduino IDE installed
* An active Wi-Fi connection
* A phone and an IFTTT Pro account (with the IFTTT app installed on the phone)

***

### 1. Where Does the Tilt Sensor Go?

The tilt sensor detects shaking and movement.<br>
In this project, the sensor is plugged into **Port 1**.

#### Wiring Diagram:

![](../assets/sema-4.png){ width="375" loading=lazy }

***

### 2. Let's Upload the Arduino Code

The code below makes the Pinoo board:

* Connect to Wi-Fi
* Read the signal coming from the tilt sensor
* Send it through **iot.pinoo.io** when movement is detected

**Note:** In the top three lines of the code, write your Wi-Fi name, your Wi-Fi password and the **TOKEN** of your device on iot.pinoo.io. The code uses the Pinoo SDK.

!!! warning "Before uploading: Huge APP"
    The Wi-Fi and iot.pinoo.io libraries are big, so the code barely fits in the default space. In Arduino IDE, open the **Tools > Partition Scheme** menu and choose **Huge APP (3MB No OTA/1MB SPIFFS)**. If you don't, you may get a "Sketch too big" error.

```arduino
#include <Pinoo.h>
#include <WiFi.h>
#include <Arduino_MQTT_Client.h>
#include <ThingsBoard.h>

// ---- Change these three lines to your own details ----
const char* WIFI_ADI   = "Your Wi-Fi Name";
const char* WIFI_SIFRE = "Your Wi-Fi Password";
const char* TOKEN      = "Device Token";   // access token of your device on iot.pinoo.io
// ---------------------------------------------------

const char* SUNUCU = "iot.pinoo.io";
const uint16_t PORT = 1883;

Pinoo_Tilt egimSensoru(DOOR1);  // Tilt sensor on Port 1

WiFiClient wifiIstemcisi;
Arduino_MQTT_Client mqttIstemcisi(wifiIstemcisi);
ThingsBoard tb(mqttIstemcisi);

bool oncekiHareket = false;

void wifiyeBaglan() {
  Serial.print("Connecting to Wi-Fi");
  WiFi.begin(WIFI_ADI, WIFI_SIFRE);
  while (WiFi.status() != WL_CONNECTED) {
    delay(500);
    Serial.print(".");
  }
  Serial.println(" connected!");
}

bool sunucuyaBaglan() {
  Serial.println("Connecting to iot.pinoo.io...");
  if (!tb.connect(SUNUCU, TOKEN, PORT)) {
    Serial.println("Could not connect. Check the TOKEN.");
    return false;
  }
  Serial.println("Connected to iot.pinoo.io!");
  return true;
}

void setup() {
  Serial.begin(115200);
  egimSensoru.begin();
  wifiyeBaglan();
}

void loop() {
  // If the connection dropped, reconnect
  if (WiFi.status() != WL_CONNECTED) {
    wifiyeBaglan();
    return;
  }
  if (!tb.connected() && !sunucuyaBaglan()) {
    delay(3000);
    return;
  }
  tb.loop();

  // Send right away when the movement state changes
  bool hareket = egimSensoru.isTilted();
  if (hareket != oncekiHareket) {
    oncekiHareket = hareket;
    tb.sendTelemetryData("hareketVar", hareket);
    Serial.print("Movement state sent: ");
    Serial.println(hareket ? "Yes" : "No");
  }

  delay(50);
}
```

***

### 3. Creating a Notification Rule in IFTTT

1. Go to [ifttt.com](https://ifttt.com) and sign in. Also install the **IFTTT** app on your phone and sign in with the same account.
2. Press the **Create** button.

#### If This: Webhooks

1. Click **If This**, type **Webhooks** in the search box and select it.
2. Choose **Receive a web request**.
3. Type `hareketVar` in the **Event Name** box and press **Create trigger**.

#### Then That: Notification

1. Click **Then That**, type **Notifications** in the search box and select it.
2. Choose **Send a notification from the IFTTT app**.
3. Type this in the message box: `Pinoo detected movement!`
4. Press **Create action** → **Continue** → **Finish**.

!!! warning "Webhooks needs IFTTT Pro"
    IFTTT only unlocks the Webhooks service with a Pro membership. That's why you need an IFTTT Pro account for this project.

!!! note "What about SMS?"
    IFTTT's SMS service only works with phone numbers in the USA and Canada. Everywhere else, use the **Email** or **Telegram** service for your notifications.

#### Get your IFTTT key

1. Open the [ifttt.com/maker_webhooks](https://ifttt.com/maker_webhooks) page and click **Documentation** at the top right.
2. At the top of the page, copy the key shown after **Your key is:**. We'll use this key in the next step.

***

### 4. Letting IFTTT Know from iot.pinoo.io

When there's movement, the board sends `hareketVar: true` to iot.pinoo.io. Now we'll teach iot.pinoo.io this: "When this data arrives, call IFTTT."

1. On iot.pinoo.io, go to the **Rule Chains** tab and open the **Root Rule Chain**.
2. Drag a **script** (filter) node from the list on the left onto the screen. Name it `Is there movement?` and write this inside:

    ```javascript
    return msg.hareketVar == true;
    ```

3. Draw an arrow from the **Message Type Switch** node to this new node and choose **Post telemetry** as the link type.
4. Drag a **rest api call** (external) node from the list on the left and fill it in like this:
    * **Endpoint URL pattern**: `https://maker.ifttt.com/trigger/hareketVar/with/key/IFTTT_ANAHTARINIZ` (replace `IFTTT_ANAHTARINIZ` with your IFTTT key)
    * **Request method**: `POST`
5. Draw an arrow from the `Is there movement?` node to this node and choose **True** as the link type.
6. Save the chain by pressing the check mark at the bottom right.

Now, every time the board detects movement, iot.pinoo.io triggers the `hareketVar` event in IFTTT. Then IFTTT sends the notification to your phone.

***

### 5. Let's Test It

1. Upload the code to your board.
2. Gently shake or tilt the tilt sensor.
3. You'll see `Movement state sent: Yes` in the Serial Monitor.
4. Within a few seconds, the notification **Pinoo detected movement!** arrives on your phone. 📩

***

### Safety and Tips

* Make sure the tilt sensor is connected properly (if GND is connected wrong, it won't work)
* If no notification arrives, check that notifications are allowed for the IFTTT app on your phone
* In IFTTT, you can see whether the applet was triggered in its **Activity** section
* Don't share your IFTTT key with anyone

---
icon: material/chart-line
---

# Showing Data from Pinoo Moto on iot.pinoo.io

In this project, we'll send the data we read from a sensor connected to Pinoo Moto (for example, a **Light/LDR Sensor** plugged into **Port 3**) to the **iot.pinoo.io** platform through the ESP-01 Wi-Fi bridge, and show it on the web with a live gauge and history charts.

We'll also use the control widgets on the web dashboard (a switch and a slider) to remotely control the **DC Motor**, the **Built-in Buzzer** and the **RGB LED** on Pinoo Moto.

***

## 1. Project Architecture

```mermaid
sequenceDiagram
    participant Sensor as Pinoo Sensor (LDR)
    participant Moto as Pinoo Moto (ATmega328P)
    participant ESP as ESP-01 (SmartProv Bridge)
    participant TB as iot.pinoo.io (Dashboard)

    Note over Sensor,Moto: One reading every 3 seconds
    Sensor->>Moto: Light Level (E.g.: 82%)
    Moto->>ESP: Serial: {"light": 82}
    ESP->>TB: MQTT Telemetry (v1/devices/me/telemetry)
    TB->>TB: Gauge & Chart Update Live
    
    Note over TB,Moto: Remote Motor / Actuator Control (RPC)
    TB->>ESP: MQTT RPC: {"method":"setMotor","params":200}
    ESP->>Moto: Serial: RPC:1:{"method":"setMotor","params":200}
    Moto->>Moto: handleRpc() -> DC Motor Spins at Speed 200!
    Moto->>ESP: Serial: RPC_RESP:1:{"status":"ok"}
    ESP->>TB: MQTT Response: v1/devices/me/rpc/response/1
```

***

## 2. Pinoo Moto Arduino Code (Client & RPC Handler)

All the robot's intelligence and actuator control live inside Pinoo Moto. Since the ESP-01 only works as a bridge, when you add a new motor or sensor you only need to update the Pinoo Moto code!

!!! danger "Important"

    **IMPORTANT REMINDER:** While uploading the code to the Pinoo Moto board with USB, **temporarily remove the ESP-01 module from its socket.** After the upload is finished, plug the ESP-01 back in.

The code is exactly the same as the `examples/Pinoo_Moto/ThingsBoard_ESP01/PinooMoto_ThingsBoard_Client` example in the SDK (Pinoo SDK 1.0.5 and later). You can also open it in the Arduino IDE from **File > Examples > Pinoo > Pinoo\_Moto > ThingsBoard\_ESP01**.

```cpp
/**
 * @file PinooMoto_ThingsBoard_Client.ino
 * @brief Smart ThingsBoard Client and RPC Handler for Pinoo Moto
 * 
 * This program is uploaded to the Pinoo Moto board (ATmega328P).
 * It talks to the ESP-01 module on the board (programmed with SmartProv) over the Serial Port (9600 Baud).
 * 
 * HOW IT WORKS:
 * 1. The ESP-01 side is a fully "transparent bridge"; it manages the Wi-Fi and ThingsBoard connection.
 * 2. The Pinoo Moto side holds all the robot logic and RPC definitions:
 *    - It reads sensor data and passes it to the ESP-01 in JSON format (Sending Telemetry).
 *    - It parses the remote control commands (RPC) from ThingsBoard and runs the motors/actuators.
 *    - If needed, it sends an RPC response back to ThingsBoard.
 *    - It can reset the ESP-01's Wi-Fi settings from a state or a button on the board ("SYS:RESET_WIFI").
 * 
 * 3. Kart Pinoo Kontrol Merkezi ile aktive edildiyse iot.pinoo.io token'ı Pinoo Moto'nun
 *    EEPROM'unda durur. Bu yazılım onu ESP-01'e "SYS:TOKEN:<token>" satırıyla verir; böylece
 *    ESP-01 kurulum sayfasında token kutusu boş bırakılabilir (aktivasyon token'ı önceliklidir).
 * 4. Pinoo Kontrol Merkezi aktivasyonu dahili Bluetooth modülü (JDY-23) üzerinden yapılır:
 *    PCC "Z#" (seri numarası), "K?#" (token var mı) ve "K<token>#" (token'ı kaydet) gönderir,
 *    yanıtlar da '#' ile biter. Bu yazılım yüklüyken ayrı aktivasyon yazılımı gerekmez.
 * 5. RGB LED durumları: turuncu = ESP-01 kurulum modunda, yeşil flaş = iot.pinoo.io'ya bağlandı,
 *    kırmızı flaş = bağlantı reddedildi/koptu, mor = ESP-01'de token yok (kart aktive edilmemiş).
 * IMPORTANT:
 * While uploading this code to Pinoo Moto, the ESP-01 module MUST BE TEMPORARILY REMOVED from the board socket!
 * After the upload is finished, the ESP-01 must be plugged back in.
 * 
 * @author Pinoo Robotics
 */

#include <Pinoo.h>
#include <EEPROM.h>
#include <avr/boot.h>

// =============================================================================
// HARDWARE AND COMPONENT DEFINITIONS
// =============================================================================

// LDR (Light Sensor) connected to Door 3
Pinoo_Ldr ldr(DOOR3);

// Built-in Passive Buzzer on Pinoo Moto (Pin 8)
Pinoo_Buzzer buzzer(PINOO_MOTO_INTERNAL_BUZZER);

// Built-in RGB LED on Pinoo Moto (Pin 9)
Pinoo_RgbLed rgb(PINOO_MOTO_INTERNAL_RGB, 2);

// Motor 1 (for DC Motor control)
Pinoo_DcMotor motor1(MOTOR1);

// Last commanded state (used to answer ThingsBoard "get" requests)
int  motorSpeed = 0;        // -255 .. 255
bool buzzerOn   = false;
bool ledOn      = false;

// Telemetry sending period (ms)
const unsigned long TELEMETRY_INTERVAL = 3000;
unsigned long lastTelemetryTime = 0;

// =============================================================================
// RPC (REMOTE CONTROL) COMMAND HANDLER (RPC DISPATCHER)
// =============================================================================
/**
 * The RPC commands coming from the ThingsBoard platform are handled here.
 * When you want to add a new control (e.g.: a servo, other motors),
 * you only need to add a new "else if" to this function!
 */
bool handleRpc(String requestId, String method, String params) {
  bool handled = false;  // Was the command recognised and applied?
  bool resetRequested = false;
  String reply = "";     // If empty, {"status":"ok"} / {"status":"error"} is returned

  // 1. DC Motor Speed and Direction Control
  // Example ThingsBoard call: method = "setMotor", params = 150 (between -255 and 255)
  if (method.equalsIgnoreCase("setMotor") || method.equalsIgnoreCase("motorSpeed")) {
    int speed = params.toInt();
    motor1.setSpeed(speed);
    motorSpeed = constrain(speed, -255, 255);
    handled = true;
  }
  // 2. Stop the Motor
  else if (method.equalsIgnoreCase("stopMotor")) {
    motor1.stop();
    motorSpeed = 0;
    handled = true;
  }
  // 3. Buzzer Control (On/Off or Frequency)
  // Example: method = "setBuzzer", params = true / false / 1 / 0 / 1500
  else if (method.equalsIgnoreCase("setBuzzer")) {
    if (params == "true" || params == "1") {
      buzzer.playTone(1000); // Play a 1000 Hz sound
      buzzerOn = true;
    } else if (params == "false" || params == "0") {
      buzzer.stop();
      buzzerOn = false;
    } else {
      // If a number was given as frequency, play that tone
      int freq = params.toInt();
      if (freq > 0) { buzzer.playTone(freq); buzzerOn = true; }
      else { buzzer.stop(); buzzerOn = false; }
    }
    handled = true;
  }
  // 4. Built-in RGB LED Color Control
  else if (method.equalsIgnoreCase("setLed")) {
    if (params == "true" || params == "1") {
      rgb.setColorAll(0, 255, 0); // Green
      ledOn = true;
      handled = true;
    } else if (params == "false" || params == "0") {
      rgb.clear();
      ledOn = false;
      handled = true;
    } else if (params.equalsIgnoreCase("red") || params.equalsIgnoreCase("kirmizi")) {
      rgb.setColorAll(255, 0, 0);
      ledOn = true;
      handled = true;
    } else if (params.equalsIgnoreCase("blue") || params.equalsIgnoreCase("mavi")) {
      rgb.setColorAll(0, 0, 255);
      ledOn = true;
      handled = true;
    }
  }
  // 5. Remotely Reset the Wi-Fi / Token Settings (Enter Provisioning Mode)
  else if (method.equalsIgnoreCase("resetWifi")) {
    // Send the reply first, then reset (the ESP-01 restarts on reset, so the reply isn't lost)
    resetRequested = true;
    handled = true;
  }
  // 6. Status queries (for the "Get value method" field of ThingsBoard widgets)
  //    The Switch/Button widget asks for the current value at start. The reply is a plain value.
  else if (method.equalsIgnoreCase("getMotor")) {
    reply = String(motorSpeed);
    handled = true;
  }
  else if (method.equalsIgnoreCase("getBuzzer")) {
    reply = buzzerOn ? "true" : "false";
    handled = true;
  }
  else if (method.equalsIgnoreCase("getLed")) {
    reply = ledOn ? "true" : "false";
    handled = true;
  }
  else if (method.equalsIgnoreCase("getLight")) {
    reply = String(ldr.getLightPercentage());
    handled = true;
  }

  // Send the RPC response back to ThingsBoard
  // Format: RPC_RESP:<requestId>:<payload>
  // If the command wasn't recognised, "error" is returned so ThingsBoard can see the error.
  if (requestId.length() > 0) {
    Serial.print("RPC_RESP:");
    Serial.print(requestId);
    Serial.print(":");
    if (reply.length() > 0) {
      Serial.println(reply);
    } else {
      Serial.println(handled ? "{\"status\":\"ok\"}" : "{\"status\":\"error\"}");
    }
  }

  if (resetRequested) {
    Serial.flush();
    delay(300);
    Serial.println("SYS:RESET_WIFI");
    rgb.setColorAll(0, 0, 255);
  }
  return handled;
}

// =============================================================================
// JSON VALUE READER
// =============================================================================
/**
 * Returns the value of the given key from a line such as {"method":"setMotor","params":180}.
 * - The order of the fields doesn't matter ("params" can come before "method").
 * - It reads numbers, true/false and text values (quotes are removed).
 * - It returns a nested object or array value as raw text (like {r:255,g:0}).
 */
String jsonValue(const String& payload, const char* key) {
  char needle[24];
  snprintf(needle, sizeof(needle), "\"%s\":", key);

  int i = payload.indexOf(needle);
  if (i == -1) return "";
  i += strlen(needle);
  while (i < (int)payload.length() && payload[i] == ' ') i++;

  int depth = 0;
  bool inString = false;
  int j = i;
  for (; j < (int)payload.length(); j++) {
    char c = payload[j];
    if (c == '"') inString = !inString;
    if (inString) continue;
    if (c == '{' || c == '[') depth++;
    else if (c == '}' || c == ']') {
      if (depth == 0) break;  // End of the outer object
      depth--;
    }
    else if (c == ',' && depth == 0) break;
  }

  String value = payload.substring(i, j);
  value.replace("\"", "");
  value.trim();
  return value;
}

// =============================================================================
// ACTIVATION TOKEN
// =============================================================================
// Pinoo Control Center activation stores the token at the end of EEPROM:
// 956-957 'P','T' marker, 958 length, token from 959 on.
const int TOKEN_ADRES = 956;

String aktivasyonToken() {
  if (EEPROM.read(TOKEN_ADRES) != 'P' || EEPROM.read(TOKEN_ADRES + 1) != 'T') return "";
  uint8_t n = EEPROM.read(TOKEN_ADRES + 2);
  if (n == 0 || n > 64) return "";
  String t;
  for (uint8_t i = 0; i < n; i++) t += (char)EEPROM.read(TOKEN_ADRES + 3 + i);
  return t;
}

// Board serial for activation (PCC): ATmega328P signature row, 18 hex digits.
String seriNumarasi() {
  String s;
  for (uint8_t i = 0; i < 10; i++) {
    if (i == 6) continue;  // 0x14 is skipped
    uint8_t b = boot_signature_byte_get(0x0E + i);
    if (b < 0x10) s += '0';
    s += String(b, HEX);
  }
  s.toUpperCase();
  return s;
}

bool tokenKaydet(const String& t) {
  if (t.length() == 0 || t.length() > 64) return false;
  EEPROM.update(TOKEN_ADRES, 'P');
  EEPROM.update(TOKEN_ADRES + 1, 'T');
  EEPROM.update(TOKEN_ADRES + 2, (uint8_t)t.length());
  for (uint8_t i = 0; i < t.length(); i++) EEPROM.update(TOKEN_ADRES + 3 + i, t[i]);
  return aktivasyonToken() == t;
}

// Give the token to the ESP-01 (sends nothing if the board has no token).
void tokenGonder() {
  String t = aktivasyonToken();
  if (t.length() == 0) return;
  Serial.print("SYS:TOKEN:");
  Serial.println(t);
}

// =============================================================================
// INCOMING SERIAL DATA PARSER
// =============================================================================
void processIncomingSerial(String line) {
  // PCC activation commands over the built-in Bluetooth (JDY-23): Z#, K?#, K<token>#
  if (line.endsWith("#")) {
    String k = line.substring(0, line.length() - 1);
    if (k == "Z") {
      Serial.println("Z" + seriNumarasi() + "#");
    } else if (k == "K?") {
      Serial.println(aktivasyonToken().length() > 0 ? "K1#" : "K0#");
    } else if (k.length() > 1 && k[0] == 'K') {
      bool ok = tokenKaydet(k.substring(1));
      Serial.println(ok ? "KOK#" : "KERR#");
      if (ok) tokenGonder();  // let the ESP-01 connect with the new token right away
    }
    return;
  }
  // Format: RPC:<requestId>:<json_payload>
  // E.g.: RPC:1:{"method":"setMotor","params":180}
  if (line.startsWith("RPC:")) {
    int firstColon = line.indexOf(':');
    int secondColon = line.indexOf(':', firstColon + 1);

    if (secondColon != -1) {
      String requestId = line.substring(firstColon + 1, secondColon);
      String payload = line.substring(secondColon + 1);

      // Parse the method and parameter from the JSON (field order doesn't matter)
      String method = jsonValue(payload, "method");
      String params = jsonValue(payload, "params");

      if (method.length() > 0) {
        handleRpc(requestId, method, params);
      }
    }
  }
  // ESP-01 Status Messages
  else if (line == "[STATUS:SETUP_MODE]") {
    // The ESP-01 is in setup mode (AP open); tell the user by turning the RGB LED orange
  // ESP-01 açıldı, Wi-Fi'ye bağlandı ya da token istiyor: aktivasyon token'ını ver
  // ESP-01 started, joined Wi-Fi or needs a token: hand over the activation token
  else if (line == "[PINOO_MOTO_ESP01_SMARTPROV_START]" ||
           line == "[STATUS:WIFI_CONNECTED]" ||
           line == "[ERROR:TB_TOKEN_EMPTY]") {
    tokenGonder();
    // Kartta da token yoksa mor yak: kart henüz aktive edilmemiş
    if (line == "[ERROR:TB_TOKEN_EMPTY]" && aktivasyonToken().length() == 0) rgb.setColorAll(120, 0, 255);
  }
    // (on a NeoPixel, a green value above 100 turns it yellowish, so we use 40)
    rgb.setColorAll(255, 40, 0);
  }
  else if (line == "[STATUS:TB_CONNECTED]") {
    // Connected to ThingsBoard successfully; green flash
    rgb.setColorAll(0, 255, 0);
    delay(200);
    rgb.clear();
  }
  else if (line.startsWith("[ERROR:TB_CONNECT_FAILED")) {
    // Sunucu bağlantıyı reddetti (yanlış/eski token ya da ağ sorunu); kırmızı flaş
    rgb.setColorAll(255, 0, 0);
    delay(200);
    rgb.clear();
  }
  else if (line == "[STATUS:TB_DISCONNECTED]") {
    // Connection lost; red flash
    rgb.setColorAll(255, 0, 0);
    delay(200);
    rgb.clear();
  }
}

// =============================================================================
// SETUP
// =============================================================================
void setup() {
  // Communication with the ESP-01 (9600 baud)
  Serial.begin(9600);

  // Start the hardware
  ldr.begin();
  buzzer.begin();
  rgb.begin();
  rgb.setBrightness(40);
  rgb.clear();
  motor1.begin();

  // Start-up LED effect (Blue)
  rgb.setColorAll(0, 0, 255);
  delay(400);
  rgb.clear();

  // ESP-01 Pinoo Moto'dan önce açılmış olabilir; token'ı bir kez de burada ver
  // The ESP-01 may have started first; hand over the token once here as well
  tokenGonder();
}

// =============================================================================
// LOOP
// =============================================================================
void loop() {
  // 1. SEND TELEMETRY (Pass Sensor Data to ThingsBoard)
  unsigned long currentMillis = millis();
  if (currentMillis - lastTelemetryTime >= TELEMETRY_INTERVAL) {
    lastTelemetryTime = currentMillis;

    int lightPercentage = ldr.getLightPercentage();

    // Send the data to the ESP-01 as a standard JSON line
    // The ESP-01 publishes this line straight to the ThingsBoard telemetry topic.
    Serial.print("{\"light\":");
    Serial.print(lightPercentage);
    Serial.println("}");
  }

  // 2. LISTEN FOR INCOMING COMMANDS (ThingsBoard RPC -> ESP-01 -> Pinoo Moto)
  while (Serial.available()) {
    String line = Serial.readStringUntil('\n');
    line.trim();
    if (line.length() > 0) {
      processIncomingSerial(line);
    }
  }
}
```

### Supported RPC commands

| Method                          | `params`                                                                        | What does it do?                                                        | Reply                                                         |
| ------------------------------- | ------------------------------------------------------------------------------- | ----------------------------------------------------------------------- | ------------------------------------------------------------- |
| `setMotor` (or `motorSpeed`)    | `-255` … `255`                                                                  | Sets the speed and direction of `MOTOR1`.                               | `{"status":"ok"}`                                             |
| `stopMotor`                     | not needed                                                                      | Stops `MOTOR1`.                                                         | `{"status":"ok"}`                                             |
| `setBuzzer`                     | `true` / `1` (1000 Hz), `false` / `0` (off) or a frequency (Hz)                 | Plays or silences the built-in buzzer.                                  | `{"status":"ok"}`                                             |
| `setLed`                        | `true` / `1` (green), `false` / `0` (off), `red` / `kirmizi`, `blue` / `mavi`   | Sets the color of the built-in RGB LED.                                 | `{"status":"ok"}`. For an unknown color `{"status":"error"}`  |
| `resetWifi`                     | not needed                                                                      | Erases the ESP-01's Wi-Fi and token settings and puts it in setup mode. | `{"status":"ok"}`                                             |
| `getMotor`                      | not needed                                                                      | Returns the last motor speed that was set.                              | A number, e.g. `120`                                          |
| `getBuzzer`                     | not needed                                                                      | Is the buzzer on?                                                       | `true` / `false`                                              |
| `getLed`                        | not needed                                                                      | Is the RGB LED on?                                                      | `true` / `false`                                              |
| `getLight`                      | not needed                                                                      | Reads the light percentage (LDR) right now.                             | A number, e.g. `82`                                           |
| (any other name)                |                                                                                 | Does nothing.                                                           | `{"status":"error"}`                                          |

!!! info "Info"

    Switch and Knob widgets ask for the current value when they open. In the widget settings, write `getBuzzer` (switch) or `getMotor` (slider) in the **Get value method** field. If you leave it empty, the widget calls `getValue`; the board doesn't recognize it, so it returns `{"status":"error"}` and the widget may show a timeout. To add a new control (for example a servo), you only need to add an `else if` to the `handleRpc()` function in the code. Unknown commands return `{"status":"error"}`, so the error shows up on the dashboard.

***

## 3. Creating a Dashboard on iot.pinoo.io

To watch the data from Pinoo Moto live, let's create a dashboard:

1. Log in to your account at [iot.pinoo.io](https://iot.pinoo.io).
2. In the left menu, click the **Dashboards** tab.
3. Click the **+** icon at the top right and choose **Create new dashboard**.
4. Type `Pinoo Moto Control Panel` as the title and press the **Add** button.
5. Open the dashboard you created and click the orange **Pencil (Edit)** icon at the bottom right.

***

## 4. Adding Widgets

!!! warning "Warning"

    Make sure you select the **Pinoo Moto device** in the **Target device** field of every widget. If another device (for example an ESP32 device) is selected, the commands go to that device, the Moto doesn't answer, and the widget shows a "Request timeout" error.

### Widget 1: Gauge (Live Light Level)

1. Click the **Add new widget** button.
2. **Select a bundle:** Choose `Analog gauges` or `Digital gauges`.
3. Click a gauge design you like.
4. **Data source:** Device -> Select your device -> Client/Telemetry Key: `light`. Unit: `%` (Min: 0, Max: 100).
5. Press the **Add** button.

### Widget 2: Time Series Line Chart (Light Level History)

1. Click the **Add new widget** button.
2. **Select a bundle:** `Timeseries` -> choose **Timeseries Line Chart**.
3. Connect your device and the `light` key as the data source.
4. Watch the chart of the last few minutes change live.

### Widget 3: Remote Buzzer On/Off (Switch Control)

1. Click the **Add new widget** button.
2. **Select a bundle:** `Control widgets` -> choose **Switch Control** (On/Off Switch).
3. **Target device:** Select your Pinoo Moto device.
4. **RPC Settings:**
   * **Set value method:** `setBuzzer`
   * **Get value method:** `getBuzzer` (don't leave it empty, or the widget will show a timeout)
5. Press the **Add** button.

### Widget 4: Remote Motor Speed Slider (Knob / Slider)

1. Click the **Add new widget** button.
2. **Select a bundle:** `Control widgets` -> choose **Knob Control** or **Slider**.
3. **RPC Settings:**
   * **Set value method:** `setMotor`
   * **Get value method:** `getMotor`
   * **Minimum:** `-255` (Full speed backward) | **Maximum:** `255` (Full speed forward)
4. Save it. Now you can set the motor speed live from the screen!

### Widget 5 (optional): RPC Debug Terminal

To try commands without setting up a widget, you can add an **RPC debug terminal** from **Control widgets**. Select Pinoo Moto as the target device and type commands in this form: `<method> <params>`. Examples:

```
setMotor 120
getMotor
resetWifi
```

If you type something like `setMotor params 120`, the text `params` is sent as the parameter. Only type the method and the value.

***

## 5. Live Test and Check

1. Power up your Pinoo Moto board.
2. Within a few seconds, the ESP-01 module connects to your Wi-Fi network and the **iot.pinoo.io** server (when the connection is made, the RGB LED on Pinoo Moto flashes green for a moment).
3. Open the **Pinoo Moto Control Panel** from your computer or phone.
4. **Light Level:** Cast a shadow over the LDR and watch the value on the gauge and the chart go down.
5. **Buzzer:** Turn the switch on and check that the built-in buzzer plays.
6. **Motor:** Move the slider and watch the DC motor connected to the Motor 1 channel speed up and change direction.

***

## 6. Troubleshooting Guide

| Problem                                                    | Possible Cause                                                          | Fix                                                                                                                                    |
| ---------------------------------------------------------- | ----------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------- |
| **Error while uploading code to Pinoo Moto (`stk500`)**    | The ESP-01 is plugged into its socket.                                  | Remove the ESP-01 from the socket, upload the code, then plug it back in.                                                              |
| **The Pinoo Moto RGB LED is orange**                       | The ESP-01 is in setup (AP) mode.                                       | Connect your phone to the `Pinoo_Moto_IoT_XXXX` Wi-Fi network and save the Wi-Fi and Token details.                                    |
| **Data isn't updating on iot.pinoo.io**                    | The token is wrong or the internet connection is lost.                  | To check the device token, open the portal again by holding GPIO0 for 3 seconds or by sending `SYS:RESET_WIFI` over the serial port.   |
| **The ESP-01 can't connect to Wi-Fi**                      | It's trying to connect to a 5 GHz network.                              | The ESP-01 only supports **2.4 GHz** Wi-Fi networks. Connect to your router's 2.4 GHz network.                                         |
| **Telemetry isn't sent, but Wi-Fi is connected**           | The serial port baud rates don't match.                                 | Make sure both programs use `Serial.begin(9600)`.                                                                                      |
| **The widget says "Request timeout"**                      | The widget's target device is wrong or the **Get value method** is empty. | In the widget, select Pinoo Moto as the **Target device** and write `getBuzzer` / `getMotor` in the **Get value method** field.       |

---
icon: material/car
---

# Bluetooth-Controlled 4x4 Car

In this project, you'll build a four-wheel car with Pinoo Moto and drive it with the gamepad screen of the **Pinoo Control Center** app on your phone. You turn left and right with the steering stick, go forward and backward with the throttle stick, and change gear from 1 to 4.

***

## 1. What Do You Need?

| Part | Description |
| --- | --- |
| Pinoo Moto | The board itself |
| 4 DC motors | One motor for each wheel |
| Motor power | An external battery or power supply for the VM1 / VM2 input. USB isn't enough to turn the motors |
| Phone | With the **Pinoo Control Center** app installed |
| Car chassis | 4 wheels, with the motors mounted facing each other |

***

## 2. Connecting the Motors

Each motor connects to a channel on the board's motor outputs. In the code, each wheel gets the channel below:

| Wheel | Channel used in the code | Driver block |
| --- | --- | --- |
| Left rear | `MOTOR1` | Driver 1 |
| Right rear | `MOTOR2` | Driver 1 |
| Left front | `MOTOR7` | Driver 4 |
| Right front | `MOTOR8` | Driver 4 |

All four motors are DC motors and they sit in two separate blocks, so the channels don't clash. You can see which channel belongs to which block on the [Motor Channel Map](../motors/channel-map.md) page.

!!! info "Good to know"

    The motors on the right side are mounted facing the ones on the left, so if they turned the same way, the wheels would spin the opposite way. The code takes care of this: it gives the right-side motors a speed with the opposite sign (the `setRight` function). If one side turns backward while the car goes forward, swap the two wires of that side's motor at the output.

***

## 3. Step-by-Step Setup

<div class="pinoo-steps" markdown>

### Upload the code to the board
In the Arduino IDE, make sure **Tools > Board > Pinoo AVR Boards > Pinoo Moto** is selected. Upload the code below. Instead of File > Examples, you can also open the file in the SDK's `example_projects/moto/pinoo_4x4_araba_pinoo_sdk` folder.

**If the ESP-01 module is in its socket, take it out before uploading.** The ESP-01, Bluetooth and USB use the same serial line.

### Connect the motors and the power
Connect the four motors as shown in the table above and turn on the motor power (VM1 / VM2). When the board turns on, you'll hear a short beep and the RGB LEDs will light up blue for a moment.

### Connect with your phone
Open Pinoo Control Center, choose the **Moto** board, then the **4x4 Car** project, and press **Quick Connect** for the **JDY-23 (Pinoo Board)** device (or the name of the external Bluetooth module you fitted). For detailed steps, see the [Bluetooth](../onboard/bluetooth.md) page. Once it connects, the board plays a short melody.

### Drive
Turn left and right with the **Steering** stick on the left, and go forward and backward with the **Throttle / Brake** stick on the right. Choose the speed with the **Gear 1–4** buttons in the middle. The **LED** button turns the RGB LEDs on and off.

</div>

!!! warning "Watch out"

    On your first try, hold the car with its wheels in the air. This code doesn't stop the motors by itself when the connection drops: the car keeps going with the last command. If you disconnect with the power button in the app, the board receives the `DCON` command and stops the motors.

***

## 4. The Code

The code below is exactly the same as the example in the SDK.

```cpp
// ======================================================
//   Pinoo Moto Board - 4x4 CAR CONTROL (Pinoo SDK)
//   Works with the Pinoo Control Center "Live Firmware" protocol.
//
//   Every command ends with '#'. E.g.: A40#  RON#  CONN#
//   (When testing from the Serial Monitor, type '#' as the line ending, or choose "Newline"; both work.)
//
//   A[speed][direction]#        Movement. Speed: 0..4 (0 stop, 4 full speed). Direction: 0 forward, 1 backward, 2 left, 3 right
//   E[side][direction][speed]#  One-side drive (tank drive). Side: 0 right, 1 left. Direction: 0 forward, 1 backward. Speed: 0..4
//   C[pin][4-digit frequency][duration]#  Buzzer. A frequency of 0000 silences it. Duration = (duration+1) * 250 ms
//   M0[port]#           Start RGB (this board uses the built-in RGB, so it is ignored)
//   M1[pixel][RRGGBB]#  RGB color (HEX). E.g.: M10FF0000# -> pixel 0 red. Pixels 0 and 1 are the built-in LEDs
//   M2#                 Show RGB (on this board M1 colors are applied immediately)
//   CONN# / DCON#       Connected / disconnected melodies
//   RON# / ROFF#        RGB on (green) / off
//
//   The old letter commands (F B L R G H I J S, gears 1-4) were removed; the app now sends the commands above.
// ======================================================

#include <Pinoo.h>

#if !defined(PINOO_BOARD_MOTO)
#error "Tools > Board > Pinoo AVR Boards > Pinoo Moto must be selected as the board."
#endif

// =============================================================
// Motor Declarations
// =============================================================
// Pinoo Moto PCA9685 Channel Map:
//   MOTOR1 → channels 0,1   (Left Rear)
//   MOTOR2 → channels 2,3   (Right Rear)
//   MOTOR7 → channels 12,13 (Left Front)
//   MOTOR8 → channels 14,15 (Right Front)
Pinoo_DcMotor leftRear(MOTOR1);
Pinoo_DcMotor rightRear(MOTOR2);
Pinoo_DcMotor leftFront(MOTOR7);
Pinoo_DcMotor rightFront(MOTOR8);

// Internal components
Pinoo_Buzzer buzzer(PINOO_INTERNAL_BUZZER, PASSIVE_BUZZER);  // D8
Pinoo_RgbLed rgb(PINOO_INTERNAL_RGB, 2);                     // D9, 2 NeoPixels

// =============================================================
// State
// =============================================================
const int MAX_SPEED = 255;        // setSpeed maximum
bool rgbEnabled = true;
String rxBuffer = "";             // Incoming command buffer

// =============================================================
// Left / right side drive
//   Left side motors: + value = forward.
//   The right side motors are mounted facing the other way, so for + value = forward
//   the motor gets the opposite sign. In these functions + = forward for both sides.
// =============================================================
void setLeft(int speed) {
  leftFront.setSpeed(speed);
  leftRear.setSpeed(speed);
}

void setRight(int speed) {
  rightFront.setSpeed(-speed);
  rightRear.setSpeed(-speed);
}

void stopAllMotors() {
  leftFront.stop();
  leftRear.stop();
  rightFront.stop();
  rightRear.stop();
}

// "A" command movements
// Left and right turns are the same as in the Pinoo Control Center reference firmware:
//   left: left side slow backward, right side forward
//   right: left side forward, right side slow forward
void drive(int gear, int dir) {
  if (gear <= 0) { stopAllMotors(); return; }
  int s = MAX_SPEED * gear / 4;
  switch (dir) {
    case 0: setLeft(s);      setRight(s);      break;  // forward
    case 1: setLeft(-s);     setRight(-s);     break;  // backward
    case 2: setLeft(-s / 4); setRight(s);      break;  // left
    case 3: setLeft(s);      setRight(s / 4);  break;  // right
    default: stopAllMotors(); break;
  }
}

// "E" command: one side
void driveSide(bool right, bool forward, int gear) {
  int s = MAX_SPEED * gear / 4;
  if (!forward) s = -s;
  if (right) setRight(s);
  else       setLeft(s);
}

// =============================================================
// Melodies
// =============================================================
void playToggleBeep() {
  buzzer.playTone(880, 120);  delay(150);
  buzzer.playTone(988, 120);  delay(150);
  buzzer.stop();
}

void playConnectMelody() {
  buzzer.playTone(988,  150); delay(180);
  buzzer.playTone(1319, 150); delay(180);
  buzzer.playTone(1760, 250); delay(280);
  buzzer.stop();
}

void playDisconnectMelody() {
  buzzer.playTone(392, 200);  delay(220);
  buzzer.playTone(330, 250);  delay(280);
  buzzer.playTone(262, 400);  delay(420);
  buzzer.stop();
}

// =============================================================
// Helper: 2-digit HEX → number
// =============================================================
int hexNibble(char c) {
  if (c >= '0' && c <= '9') return c - '0';
  if (c >= 'A' && c <= 'F') return c - 'A' + 10;
  if (c >= 'a' && c <= 'f') return c - 'a' + 10;
  return 0;
}

uint8_t hexByte(const String& s, int pos) {
  return (uint8_t)((hexNibble(s[pos]) << 4) | hexNibble(s[pos + 1]));
}

// =============================================================
// Command handler
// =============================================================
void handleCommand(const String& cmd) {
  if (cmd.length() == 0) return;

  // Connection and RGB on/off commands (multi-letter)
  if (cmd == "CONN") { playConnectMelody(); return; }
  if (cmd == "DCON") { stopAllMotors(); playDisconnectMelody(); return; }
  if (cmd == "RON")  { rgbEnabled = true;  playToggleBeep(); rgb.setColorAll(0, 255, 0); return; }
  if (cmd == "ROFF") { rgbEnabled = false; playToggleBeep(); rgb.clear(); return; }

  char c = cmd[0];

  // A[speed][direction]: drive
  if (c == 'A' && cmd.length() >= 3) {
    int gear = cmd[1] - '0';
    int dir  = cmd[2] - '0';
    drive(constrain(gear, 0, 4), dir);
  }
  // E[side][direction][speed]: one side
  else if (c == 'E' && cmd.length() >= 4) {
    bool right   = (cmd[1] == '0');
    bool forward = (cmd[2] == '0');
    int gear     = constrain(cmd[3] - '0', 0, 4);
    driveSide(right, forward, gear);
  }
  // C[pin][4-digit frequency][duration]: buzzer
  else if (c == 'C' && cmd.length() >= 7) {
    int note = cmd.substring(2, 6).toInt();
    int mult = cmd[6] - '0';
    if (note <= 0) {
      buzzer.stop();
    } else {
      buzzer.playTone(note, (unsigned long)(mult + 1) * 250UL);
    }
  }
  // M: RGB (M0 start, M1 color, M2 show)
  else if (c == 'M' && cmd.length() >= 2) {
    if (cmd[1] == '1' && cmd.length() >= 9) {
      int pixel = cmd[2] - '0';
      uint8_t r = hexByte(cmd, 3);
      uint8_t g = hexByte(cmd, 5);
      uint8_t b = hexByte(cmd, 7);
      if (rgbEnabled && pixel >= 0 && pixel < 2) rgb.setColor(pixel, r, g, b);
    }
    // M0 and M2: no extra action needed for the built-in LEDs
  }
}

// =============================================================
// SETUP
// =============================================================
void setup() {
  Serial.begin(9600);

  // Start the motors (this also starts the PCA9685 I2C driver)
  leftRear.begin();
  rightRear.begin();
  leftFront.begin();
  rightFront.begin();
  stopAllMotors();

  buzzer.begin();
  rgb.begin();
  rgb.setBrightness(60);
  rgb.clear();

  // Startup signal
  rgb.setColorAll(0, 100, 255);
  buzzer.playTone(1000, 100);
  delay(150);
  buzzer.stop();
  rgb.clear();
}

// =============================================================
// LOOP: collect into the buffer until '#' or a line ending arrives
// =============================================================
void loop() {
  while (Serial.available()) {
    char ch = (char)Serial.read();
    if (ch == '#' || ch == '\n' || ch == '\r') {
      handleCommand(rxBuffer);
      rxBuffer = "";
    } else if (rxBuffer.length() < 24) {
      rxBuffer += ch;
    } else {
      rxBuffer = "";  // Drop an over-long / broken command
    }
  }
}
```

***

## 5. How Does the Code Work?

The app sends short commands to the board and ends each command with the `#` character. The code collects the incoming characters in a buffer, and when `#` arrives, it handles the command.

| Command | Meaning | Example |
| --- | --- | --- |
| `A[speed][direction]#` | Movement. Speed 0–4 (0 stop, 4 full speed). Direction: 0 forward, 1 backward, 2 left, 3 right | `A40#` full speed forward |
| `E[side][direction][speed]#` | One-side drive (tank drive). Side: 0 right, 1 left. Direction: 0 forward, 1 backward | `E004#` right side forward at full speed |
| `C[pin][4-digit frequency][duration]#` | Buzzer. A frequency of `0000` silences it. Duration: (duration + 1) × 250 ms | `C610461#` 1046 Hz, 500 ms |
| `M1[pixel][RRGGBB]#` | RGB LED color (HEX). Pixels 0 and 1 | `M10FF0000#` first LED red |
| `RON#` / `ROFF#` | Turn the RGB LEDs on in green / off | |
| `CONN#` / `DCON#` | Connected / disconnected melody. `DCON` also stops the motors | |

Gears 1–4 set the speed to a quarter, a half, three quarters and all of 255. The turns work like this in the code: when turning **left**, the left side goes slowly backward and the right side goes forward. When turning **right**, the left side goes forward and the right side goes slowly forward. If you want sharper or softer turns, change the `s / 4` values in the `drive()` function.

***

## 6. Common Mistakes

| Symptom | Possible cause | Solution |
| --- | --- | --- |
| The motors don't turn at all | No motor power (VM1 / VM2) | Connect the external power |
| The car goes backward on the forward command | The wires of all four motors are reversed | Swap the motor wires at the output, or change the sign in `setLeft` / `setRight` |
| The car spins in place while going forward | The motors on one side are connected the wrong way round | Swap the wires of the motor on that side |
| The app can't find the board | The wrong board type is selected, or the phone's Bluetooth is off | Choose **Moto** in the app and turn on Bluetooth |
| No melody plays when it connects | This code isn't uploaded to the board | Upload the code, and don't forget to take out the ESP-01 |
| The code won't upload | The ESP-01 was in its socket | Take out the ESP-01, upload, then plug it back in |
| Compile error `Pinoo.h: No such file or directory` | Arduino Uno is selected as the board in the Arduino IDE | Select **Pinoo Moto** as the board |

For more solutions, see the [Troubleshooting](../troubleshooting.md) page.

***

## Next Step

* [Motor Channel Map](../motors/channel-map.md): to move the motors to other channels.
* [DC Motor](../motors/dc-motor.md): the `setSpeed`, `stop` and `brake` functions.

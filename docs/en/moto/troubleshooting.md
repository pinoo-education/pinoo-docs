---
icon: material/wrench
---

# Troubleshooting

On this page, you'll find the most common problems you might run into while working with Pinoo Moto, and how to solve them. Have a look at the headings below to find your problem.

***

## 1. The Board Doesn't Show Up on the Computer (You Can't Choose the Port)

**Symptom:** The board's port doesn't appear in the **Tools > Port** menu of the Arduino IDE.

1. **Check the cable:** The Type-C cable you're using may be a charge-only cable. Use a cable that **can transfer data**.
2. **Look in Device Manager:** On Windows, check whether the board appears under **Ports (COM & LPT)**. If there's a yellow exclamation mark, or if it doesn't appear at all, install the **CH340 driver**: [Download the CH340 driver](https://www.wch-ic.com/downloads/ch341ser_zip.html)
3. **Try a different USB port.**

***

## 2. The Code Won't Upload

**Symptom:** During upload, you get an error like `avrdude: stk500_recv(): programmer is not responding`.

* **If the ESP-01 is plugged in, take it out.** The ESP-01 socket, Bluetooth and USB share the same serial line (D0 / D1). Once the code has finished uploading, you can put the ESP-01 back.
* **Make sure you chose the right board:** **Tools > Board > Pinoo AVR Boards > Pinoo Moto**.
* **Make sure you chose the right port:** **Tools > Port**.

Uploading code while the built-in Bluetooth (JDY-23) is there doesn't cause problems. This was tested on Pinoo Moto.

***

## 3. "Pinoo" Doesn't Appear in the Board Options

**Symptom:** When you search for `Pinoo` in the **Boards Manager**, nothing comes up.

* Make sure you copied the **Boards Manager URLs** completely. For the steps, see the [Pinoo Boards Library](basics/pinoo-boards-library.md) page.
* Check your internet connection.
* Close the Arduino IDE and open it again.

***

## 4. Compile Errors (E01, E02, ...)

If you declare a module on a port that doesn't suit it, the Pinoo SDK gives an error starting with `PINOO ERROR [E..]` while compiling the code. This error is there to keep your board from getting damaged.

!!! info "Good to know"

    In the latest version of the Pinoo SDK (1.0.4 and later), the error messages are written with Pinoo Moto ports (Port 1 – Port 4). In older versions, you may see numbers like "Port 7, Port 8, Port 9, Port 10". These belong to the Pinoo ONE board. **On Pinoo Moto, the only ports are Port 1 – Port 4.** Update the Pinoo AVR Boards package from the Boards Manager.

| Error   | What does it mean?                                                                                          | Solution on Pinoo Moto                                                                    |
| ------- | ----------------------------------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------- |
| **E01** | An analog module (light, potentiometer, soil moisture, water level) was declared on a port that isn't analog | Use `DOOR3` or `DOOR4`                                                                    |
| **E02** | The module needs a digital port with two signals (ultrasonic distance). It can't go into Port 3 or Port 4   | Use `DOOR1` or `DOOR2`                                                                    |
| **E03** | The LCD screen must be connected to the I2C port                                                            | Use `DOOR4`                                                                               |
| **E04** | The joystick or line tracking sensor needs a port with two analog inputs                                    | Use `DOOR3` (`DOOR4` is also accepted, but not recommended because it shares I2C with the motor driver) |
| **E13** | A digital module (LED, button, motion, etc.) was declared on a port that isn't digital                      | Use `DOOR1` or `DOOR2`                                                                    |
| **E14** | A servo was declared on a port (`Pinoo_Servo(DOOR1)`). On Pinoo Moto, it connects to a channel of the servo motor driver | Write a channel number from 0 to 15, like `Pinoo_Servo(8)`                                |

### Example

```cpp
// WRONG: The light sensor (LDR) is an analog module, and Port 1 is digital.
Pinoo_Ldr ldr(DOOR1);   // E01

// RIGHT: Plug the light sensor into Port 3.
Pinoo_Ldr ldr(DOOR3);
```

You can see which module goes into which port in the table on the [Board Map](basics/board-map.md) page.

***

## 5. The Code Won't Compile: `Pinoo.h: No such file or directory`

**Symptom:** Compiling stops with the error `Pinoo.h: No such file or directory`.

* **Arduino Uno** (or another Arduino board) is selected as the board in the Arduino IDE. The Pinoo library only shows up when a Pinoo board is selected. Choose **Tools > Board > Pinoo AVR Boards > Pinoo Moto**.
* If **Pinoo ONE** is selected, the code compiles, but the board's motor channels don't work. Change the board to **Pinoo Moto**.

***

## 6. A Module Doesn't Work or No Value Comes In

| Symptom                                                         | Possible cause                                                               | Solution                                                                                                          |
| --------------------------------------------------------------- | ---------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------------------------- |
| Nothing happens                                                 | The module is plugged into the wrong port, or a different port is written in the code | Compare the cable with the `DOOR1`, `DOOR2`... in the code                                                        |
| The sensor value never changes                                  | `begin()` wasn't called                                                      | Write `begin()` inside `setup()` for every module                                                                 |
| The LCD screen is blank                                         | The LCD isn't plugged into Port 4, `backlight()` wasn't called, or the I2C address is different | Use `DOOR4`, write `lcd.backlight()`, and if the screen's address isn't `0x27`, give the address with `Pinoo_Lcd lcd(DOOR4, address)` |
| There are strange characters in the Serial Monitor              | The baud rate doesn't match                                                  | Set the Serial Monitor speed to the same value as `Serial.begin(...)` in the code                                 |
| The LED on the board blinks fast while the ultrasonic sensor is plugged in | Pin2 of Port 1 (D13) is the same pin as the built-in LED                     | This is normal: the ultrasonic TRIG signal goes to this pin                                                       |

***

## 7. The Motors Don't Work

* **Check the motor power:** The motors are powered from the VM1 / VM2 power inputs. USB only runs the board.
* **Check for channel clashes:** Don't use the same driver block for two different types. For details, see the [Motor Channel Map](motors/channel-map.md) page.
* **Choose the right board:** If **Pinoo Moto** isn't selected in the Arduino IDE, the motor channels won't work as expected.
* **Check the direction:** If a motor turns the wrong way, swap its wires or change the sign of the speed value.

***

## 8. No Data Comes In over Bluetooth

* The Bluetooth module shares the same serial line (D0 / D1) that's used to talk to the computer. If you keep the Serial Monitor open, data coming from Bluetooth can get mixed up.
* Make sure `bluetooth.begin(9600)` is in your code.
* If you're connecting from your phone with Pinoo Control Center, choose **Moto** as the board type. The device shows up with the name **JDY-23** and has no password.

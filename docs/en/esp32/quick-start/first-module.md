---
icon: material/puzzle
---

# 7. A Module with Text Code

You lit up your board's own lights. Now we'll **plug a module into the board**. First we'll make an LED blink, then we'll control it with a button.

## How do you plug in a module?

Every module has a cable. Both ends of the cable look like the end of a phone cable.

1. Plug one end of the cable into the **module** and the other end into a **port on the board**.
2. The small clip on the end faces up or down and only goes in one way. Push until you hear a **"click"**.
3. To unplug it, press the clip and then pull. Don't yank it out by the cable.

!!! warning "Unplug the board's cable while plugging in modules"

    The safest thing is to unplug the board's USB cable before plugging in or removing modules. Plug the cable back in when you're done.

## Project 1: A blinking LED :material-led-on:

<div class="grid" markdown>

<div markdown>

**What you need**

* LED module
* 1 module cable

**Connection**

Plug the LED module into **Port 1**. Port 1 is purple, which means it's for on/off jobs.

</div>

```mermaid
flowchart LR
  K["Pinoo ESP32<br/>Port 1"] -- cable --> L["LED module"]
```

</div>

Open a new sketch and paste this:

```cpp title="BlinkingLed.ino"
#include <Pinoo.h>

Pinoo_Led led(DOOR1);   // LED module on Port 1

void setup() {
  led.begin();          // Prepare the LED
}

void loop() {
  led.turnOn();         // Turn the LED on
  delay(500);           // Wait half a second
  led.turnOff();        // Turn the LED off
  delay(500);
}
```

Press **Verify** :material-check: and **Upload** :material-arrow-right:. The LED should blink every half second. :bulb:

!!! info "What does DOOR1 mean?"

    In Pinoo code, ports are called **doors**. `DOOR1` means "Port 1". If you plug the LED into another port, change the number in the code too: `DOOR2`, `DOOR3`…

## Project 2: The LED lights up when you press the button :material-gesture-tap-button:

Now let's control the LED with a button. The LED stays on as long as you hold the button down, and turns off when you let go. Just like a doorbell!

**Connection:** keep the LED module on **Port 1**. Plug the button module into **Port 2**.

```mermaid
flowchart LR
  B["Button<br/>Port 2"] -- "pressed?" --> E["Pinoo ESP32<br/>decides"]
  E -- "on / off" --> L["LED<br/>Port 1"]
```

```cpp title="ButtonLed.ino"
#include <Pinoo.h>

Pinoo_Button button(DOOR2);   // Button on Port 2
Pinoo_Led led(DOOR1);         // LED on Port 1

void setup() {
  button.begin();
  led.begin();
}

void loop() {
  if (button.isPressed()) {   // If the button is pressed...
    led.turnOn();             // ...turn the LED on
  } else {                    // Otherwise...
    led.turnOff();            // ...turn the LED off
  }
}
```

!!! info "What do if and else mean?"

    The code thinks like this: *"**If** the button is pressed, turn the LED on; **else** (otherwise), turn it off."* It checks this thousands of times per second. That's why the LED lights up the moment you press the button.

## Try it yourself

??? example "Challenge 1: A reversed button"

    Make the LED **turn off** when you press the button and **turn on** when you let go. Hint: swap the `turnOn` and `turnOff` lines.

??? example "Challenge 2: An on/off switch"

    Make the LED change state each time you press the button: on with one press, off with the next. Hint: `led.toggle()` flips the LED's state. Call `toggle()` when the button is pressed, then wait until you lift your finger:

    ```cpp
    void loop() {
      if (button.isPressed()) {
        led.toggle();                   // flip the state
        while (button.isPressed()) {}   // wait until the button is released
        delay(50);
      }
    }
    ```

??? example "Challenge 3: A colorful doorbell"

    Use the color lights from step 6 too: when you press the button, the board's lights turn **green**, and when you let go, they turn **red**. You'll need to combine the two codes!

## Congratulations! :trophy:

You've made your first projects with Pinoo ESP32. Now you know how to:

* :material-check-circle:{ .pinoo-ok } install Arduino IDE,
* :material-check-circle:{ .pinoo-ok } connect the board to the computer,
* :material-check-circle:{ .pinoo-ok } write code and upload it to the board,
* :material-check-circle:{ .pinoo-ok } plug in and use modules.

## What's next?

<div class="grid cards" markdown>

-   :material-puzzle-outline: **Other modules**

    ---

    Buzzer, light sensor, distance sensor and more.

    [:octicons-arrow-right-24: Using the modules](../modules/led.md)

-   :material-map-outline: **Board map**

    ---

    The full list of which module goes into which port.

    [:octicons-arrow-right-24: Pinoo ESP32 Board Map](../basics/board-map.md)

-   :material-wifi: **Connect to the internet**

    ---

    Connect your board to Wi-Fi and see your data on iot.pinoo.io.

    [:octicons-arrow-right-24: Wi-Fi setup](../iot-projects/wifi-provisioning.md)

</div>

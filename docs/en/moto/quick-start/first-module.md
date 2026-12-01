---
icon: material/puzzle
---

# 5. Your First Module

Now we'll plug **an LED and a button** into the board. The LED stays on as long as you hold the button down, and turns off when you let go. Just like a doorbell!

## How do you plug in a module?

1. Plug one end of the cable into the **module** and the other end into a **port on the board**.
2. The small clip on the end only goes in one way. Push until you hear a **"click"**.
3. To unplug it, press the clip and then pull. Don't yank it out by the cable.

!!! warning "Unplug the board's cable while plugging in modules"

    The safest thing is to unplug the board's USB cable before plugging in or removing modules. Plug the cable back in when you're done.

## Connection

* Plug the LED module into **Port 1**.
* Plug the button module into **Port 2**.

```mermaid
flowchart LR
  B["Button<br/>Port 2"] -- "pressed?" --> E["Pinoo Moto<br/>decides"]
  E -- "on / off" --> L["LED<br/>Port 1"]
```

## Write and upload the code

```cpp title="ButonluLed.ino"
#include <Pinoo.h>

Pinoo_Button buton(DOOR2);   // Button on Port 2
Pinoo_Led led(DOOR1);        // LED on Port 1

void setup() {
  buton.begin();
  led.begin();
}

void loop() {
  if (buton.isPressed()) {   // If the button is pressed...
    led.turnOn();            // ...turn the LED on
  } else {                   // Otherwise...
    led.turnOff();           // ...turn the LED off
  }
}
```

Press **Verify** :material-check: and **Upload** :material-arrow-right:.

!!! info "What does DOOR1 mean?"

    In Pinoo code, ports are called **doors**. `DOOR1` means "Port 1". If you plug the module into another port, change the number in the code too.

## What should happen?

When you press the button, the LED should **turn on**, and when you let go, it should **turn off**. :bulb:

Congratulations! You've made a program that **senses** the world around the board (the button) and **reacts** to it (the LED).

## Try it yourself

??? example "Challenge: A reversed button"

    Make the LED **turn off** when you press the button and **turn on** when you let go. Hint: swap the `turnOn` and `turnOff` lines.

??? question "Compile error E01, E02 or E13"

    You've set up the module on a port that doesn't fit it. Ports 1 and 2 are digital, Port 3 is analog and Port 4 is I2C. Use `DOOR1` or `DOOR2` for the LED and the button.

[:material-arrow-right-circle: Next step: 6. Your First Motor](first-motor.md){ .md-button .md-button--primary }

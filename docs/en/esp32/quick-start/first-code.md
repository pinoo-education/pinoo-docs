---
icon: material/code-braces
---

# 6. Your First Text Code

Just like you did with blocks, we'll light up the two color lights on your board. But this time we'll **write** the code: the lights will turn **red, green, blue** in turn.

## How does code work?

Every Arduino code has two parts. You can compare it to how a day goes:

```mermaid
flowchart LR
  A(["The board turns on"]) --> B["setup()<br/>Runs once<br/><i>Like getting ready in the morning</i>"]
  B --> C["loop()<br/>Repeats forever<br/><i>Like the things you do every day</i>"]
  C --> C
```

* **`setup()`**: runs **only once** when the board turns on. This is where we get ready: "prepare the lights", for example.
* **`loop()`**: then runs **over and over, without stopping**. The real work happens here: "turn on red, wait, turn on green, wait…"

## Write the code

Open a new sketch in Arduino IDE: **File > New Sketch**. Delete everything in it and paste the code below. You can copy it with the :material-content-copy: button at the top right of the code box.

```cpp title="ColorCycle.ino"
#include <Pinoo.h>   // Load the Pinoo library

// The 2 color lights on the board (RGB LEDs)
Pinoo_RgbLed lights(PINOO_INTERNAL_RGB, 2);

void setup() {
  lights.begin();            // Prepare the lights
  lights.setBrightness(40);  // Brightness: from 0 (off) to 255 (very bright)
}

void loop() {
  lights.setColorAll(255, 0, 0);  // Turn on red
  delay(1000);                    // Wait 1 second (1000 milliseconds)

  lights.setColorAll(0, 255, 0);  // Turn on green
  delay(1000);

  lights.setColorAll(0, 0, 255);  // Turn on blue
  delay(1000);
}
```

!!! info "What is the text starting with //?"

    These are **comments**. The board doesn't read them; they're written only for us humans. They help you remember what the code does.

!!! info "What do the three numbers mean?"

    The three numbers in `setColorAll(255, 0, 0)` tell how strongly the **red, green and blue** light should shine, in that order. Each is between 0 and 255. You mix lights the way you'd mix paints!

## Upload the code to the board

<div class="pinoo-steps" markdown>

### Save

Save your code with **File > Save**. You can name it **ColorCycle**.

### Verify :material-check:

Press the **✓ Verify** button in the top bar. Arduino IDE checks your code for typing mistakes.

If you see something like this in the output window at the bottom, everything is fine:

```text
Sketch uses 280416 bytes (21%) of program storage space.
```

The first time, this step may take **1-2 minutes**. It's much faster after that.

### Upload :material-arrow-right:

Press the **→ Upload** button. The code travels through the cable to your board. Percentages will go up at the bottom:

```text
Writing at 0x00010000... (14 %)
...
Hard resetting via RTS pin...
```

If you see **Hard resetting**, the upload is finished! :tada:

</div>

## What should happen?

The two lights at the top of your board should turn **red → green → blue** in turn and repeat this forever. :red_circle: :green_circle: :blue_circle:

Congratulations, you wrote your first code and uploaded it to the board! :partying_face:

## Learn by experimenting

Change the code a little and upload it again. See what happens!

??? example "Experiment 1: Other colors"

    You can make new colors by changing the three numbers:

    | Color | Numbers |
    | --- | --- |
    | :yellow_circle: Yellow | `255, 255, 0` |
    | :orange_circle: Orange | `255, 100, 0` |
    | :purple_circle: Purple | `150, 0, 255` |
    | :white_circle: White | `255, 255, 255` |
    | :black_circle: Off | `0, 0, 0` |

    For example, `lights.setColorAll(255, 255, 0);` lights them yellow.

??? example "Experiment 2: Faster or slower"

    Change the number in `delay(1000)`. `delay(200)` switches the lights quickly, `delay(3000)` keeps each color for 3 seconds.

??? example "Experiment 3: A different color for each light"

    `setColorAll` paints both lights at once. To paint them one at a time, use `setColor`. The first light is number **0**, the second is number **1**:

    ```cpp
    lights.setColor(0, 255, 0, 0);  // light 1 red
    lights.setColor(1, 0, 0, 255);  // light 2 blue
    delay(500);
    lights.setColor(0, 0, 0, 255);  // swap
    lights.setColor(1, 255, 0, 0);
    delay(500);
    ```

    Put these two groups of lines inside `loop()` and the lights will flash like a police car! :police_car:

## Something went wrong?

??? question "It keeps saying “Failed to connect” or “Connecting........”"

    The board couldn't enter code-receiving mode. Try this:

    1. Press the **Upload** button.
    2. As soon as **Connecting…** appears at the bottom, hold down the **BOOT** button on the board.
    3. Release the button when the percentages start going up.

??? question "Error: “Pinoo.h: No such file or directory”"

    **Pinoo ESP32** isn't selected as the board, or the Pinoo package isn't installed. Go back to [step 4](install.md) and to the [board selection in step 5](connect.md).

??? question "Port not found (“No such file” or “port busy”)"

    The cable may have come out or the port may have changed. Select the port again from **Tools > Port**. If the Serial Monitor is open in another window, close it.

??? question "The upload finished, but the light doesn't turn on"

    Press the board's **EN** button once. The board restarts and the code starts running.

[:material-arrow-right-circle: Next step: 7. A Module with Text Code](first-module.md){ .md-button .md-button--primary }

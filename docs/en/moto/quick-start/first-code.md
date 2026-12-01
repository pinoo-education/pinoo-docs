---
icon: material/code-braces
---

# 4. Your First Code

We'll light up the two color lights on your board (RGB1 and RGB2) in turn: **red, green, blue**. And when the board turns on, the buzzer will make a short "beep".

## How does code work?

Every Arduino code has two parts:

```mermaid
flowchart LR
  A(["The board turns on"]) --> B["setup()<br/>Runs once<br/><i>Like getting ready in the morning</i>"]
  B --> C["loop()<br/>Repeats forever<br/><i>Like the things you do every day</i>"]
  C --> C
```

* **`setup()`**: runs **only once** when the board turns on. This is where we get ready: "prepare the lights", for example.
* **`loop()`**: then runs **over and over, without stopping**. The real work happens here.

## Write the code

Open a new sketch in Arduino IDE: **File > New Sketch**. Delete everything in it and paste the code below.

```cpp title="RenkRenk.ino"
#include <Pinoo.h>   // Load the Pinoo library

// The 2 color lights on the board (RGB1 and RGB2)
Pinoo_RgbLed isiklar(PINOO_INTERNAL_RGB, 2);
// The buzzer on the board
Pinoo_Buzzer buzzer(PINOO_INTERNAL_BUZZER, PASSIVE_BUZZER);

void setup() {
  isiklar.begin();            // Prepare the lights
  isiklar.setBrightness(40);  // Brightness: from 0 (off) to 255 (very bright)
  buzzer.begin();
  buzzer.playTone(880, 200);  // A short "beep" at start-up (880 Hz, 200 milliseconds)
}

void loop() {
  isiklar.setColorAll(255, 0, 0);  // Turn on red
  delay(1000);                     // Wait 1 second

  isiklar.setColorAll(0, 255, 0);  // Turn on green
  delay(1000);

  isiklar.setColorAll(0, 0, 255);  // Turn on blue
  delay(1000);
}
```

!!! info "What do the three numbers mean?"

    The three numbers in `setColorAll(255, 0, 0)` tell how strongly the **red, green and blue** light should shine, in that order. Each is between 0 and 255. You mix lights the way you'd mix paints!

## Upload the code to the board

<div class="pinoo-steps" markdown>

### Save

Save your code with **File > Save**. You can name it **RenkRenk**.

### Verify :material-check:

Press the **✓ Verify** button in the top bar. If you see text starting with `Sketch uses ... bytes` in the output window at the bottom, your code has no mistakes.

### Upload :material-arrow-right:

Press the **→ Upload** button. The code travels through the cable to your board. When you see **Done uploading** at the bottom, the upload is finished! :tada:

</div>

## What should happen?

The board says **"beep"** once, then its two lights turn **red → green → blue** in turn and repeat this forever. :red_circle: :green_circle: :blue_circle:

Congratulations, you wrote your first code and uploaded it to the board! :partying_face:

## Learn by experimenting

??? example "Experiment 1: Other colors"

    `255, 255, 0` means yellow, `255, 100, 0` orange, `150, 0, 255` purple and `0, 0, 0` off. Change the numbers and upload the code again.

??? example "Experiment 2: Another note"

    Change the `880` in `playTone(880, 200)`. Small numbers make a low sound, big numbers make a high sound. `262` is the note "C" (do).

## Something went wrong?

??? question "Error: “Pinoo.h: No such file or directory”"

    **Pinoo Moto** isn't selected as the board, or the Pinoo package isn't installed. Go back to [step 2](install.md) and to the [board selection in step 3](connect.md).

??? question "“avrdude: ... not in sync” or “programmer is not responding”"

    The wrong port is selected or the cable doesn't carry data. Choose the right port from **Tools > Port**; if that doesn't help, try another cable. If an **ESP-01** module is plugged into the board, remove it: it uses the same line while code is uploading.

[:material-arrow-right-circle: Next step: 5. Your First Module](first-module.md){ .md-button .md-button--primary }

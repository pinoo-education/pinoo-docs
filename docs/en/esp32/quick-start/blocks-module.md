---
icon: material/toy-brick-plus-outline
---

# 3. First Module with Blocks

You lit your board's own lights with blocks. Now we'll **plug modules into the board**: an LED and a button. When you press the button, the LED turns on; when you let go, it turns off.

<figure class="pinoo-video-dosya" markdown="0">
  <video controls preload="metadata" poster="../assets/video/studio-ilk-modul.jpg">
    <source src="../assets/video/studio-ilk-modul.mp4" type="video/mp4">
  </video>
  <figcaption>The video for this step</figcaption>
</figure>

## How do you plug in a module?

Every module has a cable. Both ends of the cable look like the end of a phone cable.

1. Plug one end of the cable into the **module** and the other end into a **port on the board**.
2. The small clip on the end only goes in one way. Push until you hear a **"click"**.
3. To unplug it, press the clip and then pull. Don't yank it out by the cable.

!!! warning "Unplug the board's cable while plugging in modules"

    The safest thing is to unplug the board's USB cable before plugging in or removing modules. Plug the cable back in when you're done.

## Connections

<div class="grid" markdown>

<div markdown>

**What you need**

* LED module
* Button module
* 2 module cables

**Connections**

* Plug the LED module into **Port 1**.
* Plug the button module into **Port 2**.

</div>

```mermaid
flowchart LR
  B["Button module"] -- cable --> K2["Port 2"]
  K1["Port 1"] -- cable --> L["LED module"]
  subgraph P["Pinoo ESP32"]
    K1
    K2
  end
```

</div>

## The idea of the program

The board will keep asking one question: **"Is the button pressed?"**

* If **yes**: turn the LED on.
* If **no**: turn the LED off.

We do this with an **if... then... else** block. We think like this in everyday life too: *If it's raining, take an umbrella; otherwise, don't.*

When you're done, your program will look like this:

![The button and LED program in Pinoo Studio](assets/studio-butonlu-led-program.png){ .ekran loading=lazy }

!!! info "What do 1 and 0 mean?"

    Boards say **1** and **0** instead of "on" and "off". When the button is pressed it says **1**, when it isn't it says **0**. Give the LED a **1** and it turns on, give it a **0** and it turns off.

## Stack the blocks

Make sure **Upload Mode** is selected in the editor. To clear the previous program, you can drag the blocks from the workspace and drop them on the block list on the left.

<div class="pinoo-steps" markdown>

### Start and repeat

Place **Upload Pinoo Board** from **Pinoo General**, and under it **forever** from **Control**.

### If... else

From **Control**, drop the **if ... then ... else** block inside **forever**.

### The question: is the button pressed?

From **Operators**, drop the green **=** block into the hexagon-shaped slot next to **if**.

From **Sensors**, drop the **Read Button Port** block into the left box of **=**. In the block's list, set the port number to **2**. Delete the `50` in the right box of **=** and type `1`.

### Turn the LED on

From **Led and Buzzer**, drop the **Set Led Value Port** block into the first mouth of **if**. It comes with port **1**; choose **1** from the **Value** list.

### Turn the LED off

Drop another one of the same block into the mouth of **else**. Leave it as port **1**, value **0**.

### Upload

Make sure the board is connected (**Connect Board**) and press **Compile Code**. When you see **Installation is Successful**, close the message.

</div>

## What should happen?

When you press the button, the LED should **turn on**, and when you let go, it should **turn off**. :bulb:

Congratulations! You've made a program that **senses** the world around the board (the button) and **reacts** to it (the LED). All robots and smart devices work this way.

## Test yourself

??? example "Task 1: Flip it"

    Change the program so that the LED is normally on and turns off when you press the button.

    ??? tip "Hint"

        Swap the values inside **if** and **else**: `0` instead of `1`, and `1` instead of `0`.

??? example "Task 2: Play with the port number"

    Plug the LED module into **Port 3**. What do you need to change in the program?

    ??? tip "Hint"

        Change the port number in the **Set Led Value Port** blocks to `3`.

??? example "Task 3: Add a buzzer"

    If you have a buzzer module, plug it into **Port 4**. Use the **Set Buzzer Value Port** block from **Led and Buzzer** so that the buzzer beeps together with the LED when you press the button.

## What's next?

<div class="grid cards" markdown>

-   :material-keyboard-outline:{ .lg } **Coding with text**

    ***

    If you feel comfortable with blocks, move to the next level: control your board by writing code in Arduino IDE.

    [:octicons-arrow-right-24: 4. Install Arduino IDE](install.md)

-   :material-toy-brick-outline:{ .lg } **Other modules**

    ***

    Light, sound, distance, temperature... Learn how to use each module.

    [:octicons-arrow-right-24: Using the modules](../modules/led.md)

-   :material-map-outline:{ .lg } **Ports**

    ***

    Which module goes into which port, and what do the port colors mean?

    [:octicons-arrow-right-24: Pinoo ESP32 Board Map](../basics/board-map.md)

</div>

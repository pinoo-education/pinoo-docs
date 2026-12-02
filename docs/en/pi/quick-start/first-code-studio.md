---
icon: material/puzzle
---

# 4. First Code with Pinoo Studio

The easiest way to code is with **blocks**. You drag and line up blocks as if you were putting puzzle pieces together. In this step we'll make **an LED that lights up when you press a button**.

## Plug in the modules

!!! warning "Turn off the power while plugging in modules"
    The safest thing is to turn off the board's power before plugging in or removing modules.

* Plug the **button module into Port 3**.
* Plug the **LED module into Port 4**.

```mermaid
flowchart LR
  B["Button<br/>Port 3"] -- "pressed?" --> E["Pinoo Pi<br/>decides"]
  E -- "turn on / off" --> L["LED<br/>Port 4"]
```

## The idea of the program

The board will keep asking this question: **"Is the button being pressed?"**

* If **yes**: turn the LED on.
* If **no**: turn the LED off.

We do this with an **if ... then ... else** block.

## Line up the blocks

<div class="pinoo-steps" markdown>

### Open Pinoo Studio

Open **Pinoo Studio** from the Pinoo OS desktop or from the Pinoo Welcome screen. On the board screen choose the **Pinoo Pi Hat** card, switch to the **Dikey Bloklar** (Vertical Blocks) tab and click **Editörü Başlat** (Start Editor). The editor connects to the board by itself through the Raspberry Pi; you don't need to pick a port, plug in a USB cable or install a driver.

![Pinoo Studio, Pinoo Pi Hat board: Vertical Blocks tab and Start Editor button](../assets/pi-studio-dikey-bloklar.png){ width="560" loading=lazy }

### Start block

From the **Olaylar** (Events) group, drag the **🏴 tıklandığında** (when green flag clicked) block into the workspace. The program starts from this block when you click the green flag.

### Forever

Snap the **sürekli tekrarla** (forever) block under the **tıklandığında** block. Place an **eğer ... ise ... değilse** (if ... then ... else) block inside it. Use the search box on the left to find blocks.

### Question: is the button being pressed?

Put an **=** block in the space next to **eğer** (if). Put the **Buton Kapı [3] Değeri Oku** (read button) block in its left box and set the port to **3**. Type `1` in the right box.

### Turn the LED on and off

Put the **LED Kapı [4] Değeri [1] Ayarla** (set LED) block inside **eğer**: port **4**, value **1**. Put another one of the same block inside **değilse** (else) and set its value to **0**.

![The finished program in Pinoo Studio: green flag, forever, if button is 1 then LED 1, else LED 0](../assets/pi-studio-program.png){ width="700" loading=lazy }

### Upload

Upload the code to the board. Pinoo Studio turns the blocks into code and sends it to Pinoo Pi.

</div>

!!! info "What do 1 and 0 mean?"
    Boards say **1** and **0** instead of "on" and "off". When the button is pressed, it says **1**. If you give the LED **1**, it lights up; if you give it **0**, it turns off.

## What should happen?

When you press the button, the LED should **light up**, and when you let go, it should **turn off**. :bulb:

If you switch to the **code** view in Pinoo Studio, you'll see that the blocks are really turned into written code. In the next step we'll do the same thing this way, by writing it.

Well done, you made your first block program with Pinoo Pi! :partying_face:

[:material-arrow-right-circle: Next step: 5. First Code with Arduino IDE](first-code-arduino.md){ .md-button .md-button--primary }

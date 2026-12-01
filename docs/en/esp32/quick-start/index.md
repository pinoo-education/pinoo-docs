---
icon: material/rocket-launch
---

# Quick Start with Pinoo ESP32

Hi! :wave: In this guide you will take the Pinoo ESP32 board out of its box and **run your first code**. You don't need to know anything beforehand. We'll do every step together, nice and slowly.

First we'll code **with blocks**: you'll drag and drop blocks like puzzle pieces to light up your board, then control an LED with a button. Once you feel comfortable with blocks, you can move on to **coding with text** (Arduino IDE).

!!! tip "How long does it take?"

    The first two block steps take about **20-30 minutes**. The Arduino IDE part takes another 30-45 minutes; the longest bit is waiting for the programs to download. You can grab a glass of water while you wait :blush:

## What do you need?

<div class="grid cards" markdown>

-   :material-developer-board:{ .lg } **Pinoo ESP32 board**

    The board from the box. It has a gold-colored square (the ESP32) in the middle.

-   :material-usb:{ .lg } **micro-USB cable**

    It looks like a phone charging cable. It must be a cable that **can carry data** (charge-only cables won't work).

-   :material-laptop:{ .lg } **Computer**

    Windows, macOS or Linux. It must be connected to the internet.

-   :material-lightbulb-on-outline:{ .lg } **LED and button modules** *(for steps 3 and 7)*

    The small modules and cables from the Pinoo kit.

</div>

## Roadmap

At the end of each step there is a link to the next one. The first three steps use **blocks**, the next four are about **coding with text**.

```mermaid
flowchart LR
  A["1. Meet your board"] --> B["2. First code with blocks"]
  B --> C["3. A module with blocks"]
  C -. "the next level" .-> D["4-7. Text coding<br/>with Arduino IDE"]
```

**Coding with blocks** (pinoocode.com or Pinoo Studio)

| Step | What will you do? | Time |
| --- | --- | --- |
| [1. Meet Your Board](meet-the-board.md) | Learn the parts of the board and its colored ports. | 5 min |
| [2. First Code with Blocks](blocks.md) | Drag and drop blocks to flash the board's lights like a police car. | 10 min |
| [3. First Module with Blocks](blocks-module.md) | Plug in an LED and a button, and light the LED when you press the button. | 10 min |

**The next level: coding with text** (Arduino IDE)

| Step | What will you do? | Time |
| --- | --- | --- |
| [4. Install Arduino IDE](install.md) | Install the program you'll write code in (Arduino IDE) and the Pinoo package. | 15 min |
| [5. Connect the Board](connect.md) | Select your board and its port in Arduino IDE. | 5 min |
| [6. Your First Text Code](first-code.md) | Write and upload code that lights the board's lights in different colors. | 10 min |
| [7. A Module with Text Code](first-module.md) | Control the LED and the button by writing code. | 10 min |

## Mini glossary

You'll see these words a lot in the guide. Don't worry, they're all simple:

| Word | What does it mean? |
| --- | --- |
| **Code** | Text that tells the board what to do. It's like a recipe: it explains what to do, step by step. |
| **Block** | A puzzle piece with a command written on it. You make code by stacking blocks. |
| **Upload** | Sending the code you prepared to the board through the cable. |
| **Module** | A small part you plug into the board: an LED, a button, a sensor and so on. |
| **Port** | The colored, numbered sockets on the edges of the board. Modules plug into them with a cable. |
| **LED** | A small light that turns on when it gets electricity. |

[:material-arrow-right-circle: Let's start: 1. Meet Your Board](meet-the-board.md){ .md-button .md-button--primary }

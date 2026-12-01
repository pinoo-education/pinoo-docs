---
icon: material/puzzle
---

# 2. First Code with Blocks

The easiest way to code is with **blocks**. You drag blocks and stack them like puzzle pieces, and that tells the board what to do. You don't have to type a single letter! If you've used Scratch, these blocks will feel very familiar.

In this step we'll flash the board's two lights like a **police car**. :police_car:

<figure class="pinoo-video-dosya" markdown="0">
  <video controls preload="metadata" poster="../assets/video/studio-ilk-kod.jpg">
    <source src="../assets/video/studio-ilk-kod.mp4" type="video/mp4">
  </video>
  <figcaption>The video for this step</figcaption>
</figure>

## Where will we stack the blocks?

You have two options. Both use the same blocks:

<div class="grid cards" markdown>

-   :material-web:{ .lg } **pinoocode.com**

    Opens in your browser, **nothing to install**. Open it with Chrome or Edge.

    [:octicons-arrow-right-24: pinoocode.com](https://pinoocode.com){ target="_blank" }

-   :material-monitor-arrow-down:{ .lg } **Pinoo Studio app**

    Pinoo Studio, installed on your computer. It also works without internet.

    [:octicons-arrow-right-24: Download Pinoo Studio](https://pinoo.io/pages/pinoo-studio){ target="_blank" }

</div>

We tested the steps on this page with the **Pinoo Studio** app. The blocks and the steps are the same on pinoocode.com.

!!! note "About the screenshots"

    The screenshots on this page show Pinoo Studio in Turkish. To switch the app to English, use the language menu in the editor. Button names in your language may differ slightly from the ones written here.

## Open the editor

<div class="pinoo-steps" markdown>

### Choose your board

Open Pinoo Studio (or go to [pinoocode.com](https://pinoocode.com){ target="_blank" }). Click **Pinoo ESP32** among the boards.

### Open Vertical Blocks

Click the **Vertical Blocks** tab at the top, then the **Start Editor** button on the right.

![The Vertical Blocks tab and the Start Editor button on the Pinoo ESP32 page](assets/studio-dikey-bloklar.png){ .ekran loading=lazy }

</div>

## There are two modes: Live Mode and Upload Mode

The editor's top bar has two buttons, **Live Mode** and **Upload Mode**. They work differently:

| | :material-cable-data: Live Mode | :material-upload: Upload Mode |
| --- | --- | --- |
| **How does it work?** | Blocks go to the board **instantly**. You click a block and the board does it right away. | All the blocks are **turned into code** and **uploaded** to the board. |
| **Is the computer needed?** | **Yes.** If the cable comes out, the board stops. | **No.** After uploading, you can unplug the cable and the board keeps working (as long as it has a power source). |
| **What is it for?** | Trying things out, exploring, playing games with the on-screen character (sprite). | Projects that run on their own: a robot, a smart lamp, an alarm... |
| **Preparation** | The **Board Firmware** is uploaded to the board once (see below). | No preparation needed. |

In this guide we'll use **Upload Mode**, because your project then stays on your board. Click **Upload Mode** in the top bar:

![The Pinoo Studio editor in Upload Mode](assets/studio-editor-program.png){ .ekran loading=lazy }

The editor has three parts:

* **Categories on the left:** colored buttons such as Control, LED and Buzzer, Sensors. Click one to see the blocks in that group.
* **Blocks in the middle:** the blocks of the selected category. You drag them from here and drop them on the right.
* **Workspace on the right:** the empty area where you build your program.

??? info "If you want to use Live Mode: Board Firmware"

    In Live Mode, the board runs special software that listens to commands from the computer. You need to upload this software to the board once:

    1. Click **Live Mode** in the top bar.
    2. Press the **Upload Board Firmware** button and wait for it to finish.

    If you upload **any other code** to the board (with Upload Mode or Arduino IDE), this software is erased. When you go back to Live Mode, you need to upload the Board Firmware again.

## Connect your board

<div class="pinoo-steps" markdown>

### Plug in the cable

Connect your board to the computer with the micro-USB cable. The small red light on the board should turn on.

### Connect Board

Click the :material-link-variant: **Connect Board** button in the top bar. In the window that opens, your board appears under **Device name** (a name like `COM20` on Windows). Press the **Connect** button next to it.

When you see "Connected", press **Go to Editor** to return to the editor.

</div>

!!! tip "Is the list empty?"

    First press the **Refresh** button at the bottom of the window. If it's still empty, your computer may not recognize the board: you need to install the board's USB driver (CP210x). The **Vertical Blocks** page in Pinoo Studio has a link to download the driver. See the ["Port menu is empty" section in step 5](connect.md#portu-sec) for details. Also make sure your cable is one that **can carry data**.

## Stack the blocks

Now let's build our program. We call the board's two lights **Left** and **Right**. While one is red, the other will be blue, and then they will swap.

When you're done, your program will look like this:

![The police light program in Pinoo Studio](assets/studio-polis-isigi-program.png){ .ekran loading=lazy }

!!! warning "Setting a color isn't enough, you have to turn the light on"

    The **Set Built-in RGB LED Color** block only **prepares** the light's color. To make the light shine in that color, you must add the **RGB LED turn on** block after it. If you forget this block, the upload succeeds but the lights never turn on.

Let's build it step by step:

<div class="pinoo-steps" markdown>

### Start block

Click **General Blocks** on the left. Drag the **Upload Pinoo Board** block and drop it on the workspace. Your program starts here.

### Repeat forever

Click **Control**. Drag the **forever** block and snap it under **Upload Pinoo Board**. Blocks join by themselves when they get close to each other.

### Color blocks

Click **LED and Buzzer**. Drop the **Set Built-in RGB LED Color** block inside the mouth of **forever**. **Left** is selected in the list and the color is **red**; leave it like that.

Add another one of the same block and snap it under the first. This time choose **Right** from the list. To make the color blue, click the color box and drag the top **Color** slider to the right, to about **65**.

### Turn on the lights

From **LED and Buzzer**, add the **RGB LED turn on** block under the two color blocks. This is the block that sends the colors you prepared to the lights.

### Wait

From **Control**, add the **wait seconds** block and change the `1` inside it to `0.5`.

### Swap

Right-click the first color block and choose **Duplicate**. All the blocks under it are copied too. Snap the copy under the wait block. Swap the colors in the copy: **Left blue**, **Right red**.

</div>

!!! info "The color slider"

    The **Color** slider goes from 0 to 100: **0 is red**, about **17 is yellow**, **33 green**, **65 blue**, **80 purple**. If you drag the **Brightness** slider to the left, the light gets darker, as if it were turning off.

## Upload to the board

Press the :material-upload: **Compile Code** button in the top bar. A window saying **Uploading...** opens. Pinoo Studio first turns your blocks into code, then sends it to the board. This may take 1-2 minutes.

When you see **Installation is Successful**, press the button to close the message. If you like, you can open the **Terminal** at the bottom to see the details of the upload.

## What should happen?

Your board's two lights should flash **red-blue, blue-red**. Just like a police car! :police_car: :red_circle: :blue_circle:

Now if you unplug the cable and connect the board to a power source (a power bank, for example), the lights still flash. That's the power of Upload Mode: the program now lives inside your board.

Congratulations, you made your first block program! :partying_face:

## Learn by experimenting

??? example "Experiment 1: Other colors"

    Pick green, yellow or purple in the color boxes. Upload the code again and see the result.

??? example "Experiment 2: Faster, slower"

    Change the `0.5` in the **wait seconds** blocks. `0.1` flashes very fast, `2` keeps each color for 2 seconds.

??? example "Experiment 3: The hidden side of code"

    Click the **C++** tab at the top of the editor. You'll see that your blocks actually turn into this text! In the code, the **RGB LED turn on** block is the `show()` line. If you want to move from blocks to text coding, you can continue from [step 4](install.md).

## Something went wrong?

??? question "I pressed Compile Code but the upload didn't start"

    First make sure you connected the board with **Connect Board**. If the connection dropped, unplug the cable, plug it back in and connect again.

??? question "The upload stopped halfway or gave an error"

    The board may not have entered code-receiving mode. Press **Compile Code** again, and as soon as the upload starts, hold down the **BOOT** button on the board; release it when the progress starts.

??? question "It said the installation was successful, but the light doesn't turn on"

    The most common reason: the **RGB LED turn on** block is missing. Color blocks only prepare the light, they don't turn it on. Make sure there is an **RGB LED turn on** block under every pair of color blocks.

    Also check that **Upload Pinoo Board** is at the very top and that the other blocks are attached to it. Blocks that stand apart are not sent to the board. If it still doesn't light up, press the board's **EN** button once.

[:material-arrow-right-circle: Next step: 3. First Module with Blocks](blocks-module.md){ .md-button .md-button--primary }

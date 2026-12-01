---
icon: material/download
---

# 4. Install Arduino IDE

!!! abstract "The next level: coding with text"

    You've learned to program with blocks. Now we'll do the same things **by writing code**. The text you saw in the **C++** tab of the block editor is exactly this. Text coding may feel a little harder at first, but it lets you do everything blocks can't.

    If you'd rather keep going with blocks, you can skip this section.

To send code you write to your board, we'll install two things on your computer:

1. **Arduino IDE**: the program you'll write your code in. Think of it as a notebook, but for the board.
2. **The Pinoo ESP32 package**: an add-on that teaches Arduino IDE about the Pinoo ESP32 board.

You do these steps **only once**. Next time you can go straight to writing code.

<div class="pinoo-steps" markdown>

### Download Arduino IDE

Go to [arduino.cc/en/software](https://www.arduino.cc/en/software){ target="_blank" }. Choose the version for your computer:

=== ":fontawesome-brands-windows: Windows"

    Click the link that says **Windows Win 10 and newer, 64 bits**.

=== ":fontawesome-brands-apple: macOS"

    If your Mac is new (M1, M2, M3…), choose **Apple Silicon**; if it's older, choose **Intel**. If you're not sure, check **About This Mac** in the :fontawesome-brands-apple: menu at the top left.

=== ":fontawesome-brands-linux: Linux"

    Download the **Linux AppImage 64 bits** version.

The page may ask for a donation. To download without donating, press the **Just Download** button.

### Install Arduino IDE

Double-click the downloaded file to open it. During installation:

* Click **I Agree** and **Next** to move forward.
* If a question like "Would you like to install this device software?" appears, choose **Install**. These drivers let your board talk to the computer.

When the installation is done, open Arduino IDE. The first time it opens, it may download a few things for a couple of minutes; just wait.

!!! tip "Want the menus in another language?"

    In the **File > Preferences** window, pick a language from the **Language** box and press **OK**. This guide uses the English menu names.

### Add Pinoo's address

We'll tell Arduino IDE where to find the Pinoo packages.

1. Open **File > Preferences**.
2. Click the small window icon :material-application-edit-outline: to the right of the **Additional boards manager URLs** box.
3. Copy and paste these **two lines** into the box that opens (you can copy them with the :material-content-copy: button at the top right):

    ```text
    https://espressif.github.io/arduino-esp32/package_esp32_index.json
    https://raw.githubusercontent.com/mobilitysoftware/pinoo_boards_arduino/main/package_pinoo_index.json
    ```

4. Press **OK** twice.

!!! info "What are these addresses for?"

    The first is the address of the ESP32's core files, the second is the address of the Pinoo boards. Think of it like adding an app store to your phone.

### Install the ESP32 package

1. Click the **Boards Manager** icon :material-developer-board: in the menu on the left. (Or use **Tools > Board > Boards Manager**.)
2. Type **esp32** in the search box.
3. Find **esp32 by Espressif Systems** and press **INSTALL**.

!!! warning "This can take a while"

    This package is big (a few hundred MB). Depending on your internet, it may take 5-10 minutes. Don't close the program while the bar at the bottom is filling up.

### Install the Pinoo ESP32 package

1. In the same search box, type **Pinoo** this time.
2. Find **Pinoo ESP32 Boards** and press **INSTALL**.

When you see **INSTALLED** next to the package, this step is done! :tada:

</div>

!!! success "Check it"

    Open the **Tools > Board** menu. If you see **Pinoo ESP32 Boards** in the list, everything is fine.

??? question "Pinoo ESP32 Boards doesn't appear in the list"

    * There may be a space at the beginning or end of the addresses you pasted. Open the **Preferences** window again and check.
    * Close Arduino IDE and open it again, then search for **Pinoo** in the Boards Manager once more.
    * Check your internet connection.

[:material-arrow-right-circle: Next step: 5. Connect the Board](connect.md){ .md-button .md-button--primary }

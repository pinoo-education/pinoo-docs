---
icon: material/download
---

# 2. Install Arduino IDE

To send code to your board, we'll install two things on your computer:

1. **Arduino IDE**: the program you'll write your code in. Think of it as a notebook, but for the board.
2. **The Pinoo AVR Boards package**: an add-on that teaches Arduino IDE about the Pinoo Moto board.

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
3. Copy and paste this line into the box that opens (you can copy it with the :material-content-copy: button at the top right):

    ```text
    https://raw.githubusercontent.com/mobilitysoftware/pinoo_boards_arduino/main/package_pinoo_index.json
    ```

4. Press **OK** twice.

!!! info "If you also use Pinoo ESP32"
    The same box may already have another address for the ESP32. Don't delete any lines; each address can sit on its own line.

### Install the Pinoo AVR Boards package

1. Click the **Boards Manager** icon :material-developer-board: in the menu on the left. (Or use **Tools > Board > Boards Manager**.)
2. Type **Pinoo** in the search box.
3. Find **Pinoo AVR Boards** and press **INSTALL**.

When you see **INSTALLED** next to the package, this step is done! :tada:

</div>

!!! success "Check it"

    Open the **Tools > Board** menu. If you see **Pinoo AVR Boards** in the list, everything is fine.

??? question "Pinoo AVR Boards doesn't appear in the list"

    * There may be a space at the beginning or end of the address you pasted. Open the **Preferences** window again and check.
    * Close Arduino IDE and open it again, then search for **Pinoo** in the Boards Manager once more.
    * Check your internet connection.

[:material-arrow-right-circle: Next step: 3. Connect the Board](connect.md){ .md-button .md-button--primary }

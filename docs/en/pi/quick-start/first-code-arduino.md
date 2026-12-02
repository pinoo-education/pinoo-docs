---
icon: material/code-braces
---

# 5. First Code with Arduino IDE

Now we'll do what you did with blocks **by writing code**. Arduino IDE comes already installed on Pinoo OS. Keep the modules as in step 4: the **button on Port 3**, the **LED on Port 4**.

## How does the code work?

* **`setup()`**: Runs **only once** when the board turns on. This is where you get things ready.
* **`loop()`**: Then runs **over and over, without stopping**. This is where the real work happens.

## Write the code

<div class="pinoo-steps" markdown>

### Open Arduino IDE

Open **Arduino IDE** from the Pinoo OS desktop or from the Pinoo Welcome screen.

### Select the board

Select the **Pinoo Pi Hat** board from the **Tools > Board** menu. **Upload Method** should be **Raspberry Pi Hat**.

![The Tools menu in Arduino IDE: Board "Pinoo Pi Hat", Upload Method "Raspberry Pi Hat"](../assets/pi-arduino-kart-menusu.png){ width="640" loading=lazy }

### Paste the code

Open a new sketch (**File > New**), delete what's inside and paste this code:

```cpp title="ButonluLed.ino"
// Port names (PORT_3, PORT_4...) come from the Pinoo Pi board definition.

void setup() {
  pinMode(PORT_3, INPUT);    // Button on Port 3
  pinMode(PORT_4, OUTPUT);   // LED on Port 4
}

void loop() {
  if (digitalRead(PORT_3) == 1) {   // If the button is pressed...
    digitalWrite(PORT_4, 1);        // ...turn the LED on
  } else {                          // Otherwise...
    digitalWrite(PORT_4, 0);        // ...turn the LED off
  }
  delay(20);
}
```
![The ButonluLed code in Arduino IDE with the "Derleme tamamlandı" (compile done) output](../assets/pi-arduino-kod-derleme.png){ width="640" loading=lazy }


### Upload

Press the **✓ Verify** button and then the **→ Upload** button.

</div>

!!! info "What does PORT_3 mean?"
    On Pinoo Pi, every port has a name in the code: `PORT_1` … `PORT_8`. On two-pin ports, the second pin is marked with `B` (for example `PORT_8B`). If you plug the module into another port, change the name in the code too. For the full list, see the [Pinoo Pi Board Map](../modules/board-map.md) page.

## What should happen?

When you press the button, the LED should **light up**, and when you let go, it should **turn off**, just like with blocks. :bulb:

Well done, you wrote code with Pinoo Pi both with blocks and as text! :trophy:

## What's next?

<div class="grid cards" markdown>

-   :material-toy-brick-outline:{ .lg } **Modules**

    ***

    Light, sound, distance, temperature... How to use each module.

    [:octicons-arrow-right-24: Using the Modules](../modules/board-map.md)

-   :material-palette:{ .lg } **Built-in components**

    ***

    RGB LED, buzzer, motors and IR receiver.

    [:octicons-arrow-right-24: Using the Built-in Components](../onboard/rgb-led.md)

-   :material-cloud-outline:{ .lg } **IoT**

    ***

    See Pinoo Pi's data on iot.pinoo.io.

    [:octicons-arrow-right-24: How Do You Use iot.pinoo.io with Pinoo Studio?](../iot/use-with-iot-pinoo-io.md)

</div>

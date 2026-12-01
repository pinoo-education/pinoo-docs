---
icon: material/map-outline
---

# Pinoo Pi Board Map

### What is the Pinoo Pi board map for?

This map lets you quickly see which module goes into which port.

Looking at the map before you start a project makes things easier. It lowers the chance of plugging something into the wrong port.

### How do you read the map?

* Look at the port numbers.
* Check the colors.
* Match the connection information on the module's page with the map.

### Terms that are easy to mix up

* **Analog port** — Used for modules whose value changes gradually.
* **Digital port** — Used for modules that work like on and off.
* **Input/output** — The board receiving data or sending data.

!!! info "Good to know"

    If a module doesn't work, first check whether it's plugged into the right port.

![](../assets/pinoo-pi-sema.png){ loading=lazy }

!!! note "The two pins of Port 3"
    Port 3 is purple-green, so it has two signal pins: **pin 2** (`PORT_3A`) and **pin 3**. Pinoo Studio 3.4 uses both (for example 3 for trig and 2 for echo with the distance sensor). The board's Arduino definition file (`pins_arduino.h`) currently only defines `PORT_3A`; for the second pin, write `3` directly in the code.

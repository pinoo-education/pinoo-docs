---
icon: material/electric-switch
---

# What Is the Relay? How Do You Use It?

### What is the relay?

A relay lets you turn more powerful devices on and off with a small signal.

This means you can control another system outside with the weak command that comes from the board.

### What does it do?

* Lamp control
* Fan control
* Automation projects

### Words you might mix up

* **Relay** — A part that works like an electric switch.
* **Switching** — Turning something on and off.
* **Electromagnet** — Something that acts like a magnet when electricity flows through it.

### Where does it plug in?

The relay module plugs into the **purple-green ports** on the Pinoo Pi. The code on this page assumes the relay is plugged into **Port 3**.

![Pinoo Pi board](../assets/pinoo-pi-kart-resmi-2.png){ width="375" loading=lazy }
/// caption
Pinoo Pi board
///
!!! warning "Watch out"

    Always be careful when you work with high-power systems using a relay. If needed, ask a teacher or an expert for help.

### Using it with Pinoo Studio

You can control the connected device by turning the relay output on and off.

### Arduino IDE code

```cpp
//Pinoo Studio

void setup() {
	pinMode(PORT_3, OUTPUT);
}

void loop() {
	digitalWrite(PORT_3, 1);
	delay(1 * 1000);
	digitalWrite(PORT_3, 0);
	delay(1 * 1000);
	
	_loop(); 
	 delay(20);
}

void _delay(float seconds){  
   long endTime = millis() + seconds * 1000;  
   while(millis() < endTime)_loop();  
} 
void _loop(){ 
} 
```

---
icon: material/led-on
---

# What Is the LED Module? How Do You Use It?

![LED Module, highlighted on the Pinoo module chart](../assets/modul-led-modulu.jpg){ width="420" loading=lazy }

### What is the LED module?

The LED module is a simple output module that gives light. It turns on when electricity comes in. It turns off when the electricity stops.

### What does it do?

* Gives a warning
* Shows a status
* Makes your project easier to see

### Words you might mix up

* **LED** — An electronic part that gives light.
* **Digital output** — A control that works like on or off.

### Where does it plug in?

The LED module plugs into the **purple ports 3 to 8** on the Pinoo Pi. The code on this page assumes the LED is plugged into **Port 3**; if you use another port, change `PORT_3` in the code (for example to `PORT_5`).

![Pinoo Pi board](../assets/pinoo-pi-kart-resmi-2.png){ width="375" loading=lazy }
/// caption
Pinoo Pi board
///
!!! info "Info"

    Purple ports are for digital modules. The LED also works with digital logic.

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

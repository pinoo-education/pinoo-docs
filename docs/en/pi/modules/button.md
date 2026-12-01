---
icon: material/gesture-tap-button
---

# What Is the Button Module? How Do You Use It?

![Button Module, highlighted in the Pinoo module chart](../assets/modul-buton-modulu.jpg){ width="420" loading=lazy }

### What is the button module?

The button module is a simple input module that you control by hand. When you press it, it sends a command to the board.

### What does it do?

* Starts an event
* Takes commands from the user
* Lets you build games and interactive projects

### Words you might mix up

* **Input module** — Lets the board get information from the outside.
* **Digital value** — Usually read as `0` or `1`.

### Where does it plug in?

The button module plugs into the **purple ports 3 to 8** on the Pinoo Pi. The code on this page assumes the button is plugged into **Port 3**. Plug an **LED module into Port 4** to light up when the button is pressed.

![Pinoo Pi board](../assets/pinoo-pi-kart-resmi-2.png){ width="375" loading=lazy }
/// caption
Pinoo Pi board
///
### Arduino IDE code

```cpp
//Pinoo Studio

void setup() {
	pinMode(PORT_3, INPUT);
	pinMode(PORT_4, OUTPUT);
}

void loop() {
	if((digitalRead(PORT_3) == 1)) {
		digitalWrite(PORT_4, 1);
	} else {
		digitalWrite(PORT_4, 0);
	}
	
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

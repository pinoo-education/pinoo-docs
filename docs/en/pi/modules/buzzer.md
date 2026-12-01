---
icon: material/volume-high
---

# What Is the Buzzer Module? How Do You Use It?

![Buzzer Module, highlighted in the Pinoo module chart](../assets/modul-buzzer-modulu.jpg){ width="420" loading=lazy }

### What is the buzzer module?

The buzzer module is an output module that makes sound. It is used in projects to make short warning sounds.

### What does it do?

* Sounds an alarm
* Gives feedback
* Adds sound to a game or project

### Words you might mix up

* **Buzzer** — A part that turns an electrical signal into sound.
* **Digital output** — A control that works with on-off logic.

### Where does it plug in?

The buzzer module plugs into the **purple ports 3 to 8** on the Pinoo Pi. The code on this page assumes the buzzer is plugged into **Port 3**; if you use another port, change `PORT_3` in the code (for example to `PORT_5`).

![Pinoo Pi board](../assets/pinoo-pi-kart-resmi-2.png){ width="375" loading=lazy }
/// caption
Pinoo Pi board
///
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

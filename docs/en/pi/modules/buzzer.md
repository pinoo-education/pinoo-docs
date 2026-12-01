---
icon: material/volume-high
---

# What Is the Buzzer Module? How Do You Use It?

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

The buzzer module plugs into the **purple ports 3 to 8** on the Pinoo Pi.
![Pinoo Pi board](../assets/pinoo-pi-kart-resmi-2.png){ width="375" loading=lazy }
/// caption
Pinoo Pi board
///
### Arduino IDE code

```cpp
//Pinoo Studio

void setup() {
	pinMode(3, OUTPUT);
}

void loop() {
	digitalWrite(3, 1);
	delay(1 * 1000);
	digitalWrite(3, 0);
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

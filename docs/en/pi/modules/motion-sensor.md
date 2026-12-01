---
icon: material/motion-sensor
---

# What Is the Motion Sensor? How Do You Use It?

![Motion Sensor, highlighted on the Pinoo module chart](../assets/modul-hareket-sensoru.jpg){ width="420" loading=lazy }

### What is the motion sensor?

The motion sensor detects whether there is movement in a place. This module is often also called a **PIR sensor**.

### What does it do?

* Detects motion
* Lets you build an automatic light system
* Is used in security and alarm projects

### Words you might mix up

* **PIR** — A motion sensor that detects changes in heat.
* **Infrared** — A kind of light close to heat that our eyes can't see.
* **Digital value** — Read like `1` for motion and `0` for no motion.

### Where does it plug in?

The motion sensor module plugs into the **purple ports 3 to 8** on the Pinoo Pi. The code on this page assumes the sensor is plugged into **Port 3**. Plug an **LED module into Port 4** to light up when motion is detected.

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

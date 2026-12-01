---
icon: material/angle-acute
---

# What Is the Tilt & Shock Sensor? How Do You Use It?

### What is the tilt and shock sensor?

This sensor detects tilting, shaking or a bump. So you can find out if something was shaken, tipped over or hit.

### What does it do?

* Detects falls
* Detects shaking
* Gives status information in moving projects

### Words you might mix up

* **Tilt** — When the sensor changes its direction.
* **Shock** — A sudden hit or shake.
* **Digital value** — Usually read as `0` or `1`.

### Where does it plug in?

The tilt and shock sensor plugs into the **purple ports 3 to 8** on the Pinoo Pi.
![Pinoo Pi board](../assets/pinoo-pi-kart-resmi-2.png){ width="375" loading=lazy }
/// caption
Pinoo Pi board
///
### Arduino IDE code

```cpp
//Pinoo Studio

void setup() {
	pinMode(3, INPUT);
	pinMode(4, OUTPUT);
}

void loop() {
	if((digitalRead(3) == 1)) {
		digitalWrite(4, 1);
	} else {
		digitalWrite(4, 0);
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

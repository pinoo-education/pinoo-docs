---
icon: material/water
---

# What Is the Water Level Sensor? How Do You Use It?

![Water Level Sensor, highlighted on the Pinoo module chart](../assets/modul-su-seviye-sensoru.jpg){ width="420" loading=lazy }

### What is the water level sensor?

The water level sensor detects the amount or height of water somewhere.

It helps you find out things like whether there is water in a container, and whether there is a little or a lot.

### What does it do?

* Checks whether there is water
* Lets you build an overflow alarm
* Is used in water tank projects

### Words you might mix up

* **Level** — The height of the water.
* **Analog value** — The value changes step by step.

### Where does it plug in?

The water level sensor plugs into the **red ports 1 and 2** on the Pinoo Pi. The code on this page assumes the sensor is plugged into **Port 2**; if you plug it into Port 1, write `PORT_1A` instead of `PORT_2A` in the code. The LCD screen in the example plugs into **Port 8**.

![Pinoo Pi board](../assets/pinoo-pi-kart-resmi-2.png){ width="375" loading=lazy }
/// caption
Pinoo Pi board
///
### Arduino IDE code

```cpp
//Pinoo Studio

#include <Wire.h>
#include <LiquidCrystal_I2C.h> 

LiquidCrystal_I2C lcd_I2C(0x27, 16, 2); 

float suseviye;

void setup() {
	Wire.setSDA(PORT_8B);  // LCD is on Port 8: route the I2C bus to Port 8
	Wire.setSCL(PORT_8A);
	lcd_I2C.init(); 
	lcd_I2C.backlight(); 
	pinMode(PORT_2A, INPUT);
	
	
	lcd_I2C.clear(); 
}

void loop() {
	
	
	suseviye = analogRead(PORT_2A);
	lcd_I2C.setCursor(0, 0); 
	lcd_I2C.print((String("Water: ") + String(suseviye))); 
	delay(0.3 * 1000);
	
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

---
icon: material/brightness-6
---

# What Is the Light Intensity Sensor? How Do You Use It?

![Light Sensor, highlighted on the Pinoo module chart](../assets/modul-isik-siddeti-sensoru.jpg){ width="420" loading=lazy }

### What is the light intensity sensor?

This sensor measures how bright or dark the room is. It is also known as an LDR.

### What does it do?

* Makes a night light
* Lets you build projects that react to light
* Measures how bright the surroundings are

### Words you might mix up

* **LDR** — A light-sensitive resistor.
* **Analog value** — A value that changes as the light goes up or down.

### Where does it plug in?

The light intensity sensor plugs into the **red ports 1 and 2** on the Pinoo Pi. The code on this page assumes the sensor is plugged into **Port 2**; if you plug it into Port 1, write `PORT_1A` instead of `PORT_2A` in the code. The LCD screen in the example plugs into **Port 8**.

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

float ldr;

void setup() {
	Wire.setSDA(PORT_8B);  // LCD is on Port 8: route the I2C bus to Port 8
	Wire.setSCL(PORT_8A);
	lcd_I2C.init(); 
	lcd_I2C.backlight(); 
	pinMode(PORT_2A, INPUT);
	
	
	lcd_I2C.clear(); 
}

void loop() {
	
	
	ldr = analogRead(PORT_2A);
	lcd_I2C.setCursor(0, 0); 
	lcd_I2C.print((String("LDR: ") + String(ldr))); 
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

---
icon: material/sprout
---

# What Is the Soil Moisture Sensor? How Do You Use It?

![Soil Moisture Sensor, highlighted on the Pinoo module chart](../assets/modul-toprak-nem-sensoru.jpg){ width="420" loading=lazy }

### What is the soil moisture sensor?

The soil moisture sensor measures whether the soil is wet or dry. It's very useful in plant and greenhouse projects.

### What does it do?

* Tells you when it's time to water
* Keeps an eye on the soil
* Lets you build smart plant projects

### Words you might mix up

* **Moisture** — The amount of water.
* **Analog value** — The value changes little by little. It isn't just on or off.

### Where does it plug in?

The soil moisture sensor plugs into the **red ports 1 and 2** on the Pinoo Pi. The code on this page assumes the sensor is plugged into **Port 2**; if you plug it into Port 1, write `PORT_1A` instead of `PORT_2A` in the code. The LCD screen in the example plugs into **Port 8**.

![Pinoo Pi board](../assets/pinoo-pi-kart-resmi-2.png){ width="375" loading=lazy }
/// caption
Pinoo Pi board
///
!!! info "Info"

    Red ports are for analog modules. This sensor gives a measured value, so it works as analog.

### Arduino IDE code

```cpp
//Pinoo Studio

#include <Wire.h>
#include <LiquidCrystal_I2C.h> 

LiquidCrystal_I2C lcd_I2C(0x27, 16, 2); 

float nem;

void setup() {
	Wire.setSDA(PORT_8B);  // LCD is on Port 8: route the I2C bus to Port 8
	Wire.setSCL(PORT_8A);
	lcd_I2C.init(); 
	lcd_I2C.backlight(); 
	pinMode(PORT_2A, INPUT);
	
	
	lcd_I2C.clear(); 
}

void loop() {
	
	
	nem = analogRead(PORT_2A);
	lcd_I2C.setCursor(0, 0); 
	lcd_I2C.print((String("Moisture: ") + String(nem))); 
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

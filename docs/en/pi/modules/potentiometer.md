---
icon: material/knob
---

# What Is the Potentiometer? How Do You Use It?

![Potentiometer, highlighted on the Pinoo module chart](../assets/modul-potansiyometre.jpg){ width="420" loading=lazy }

### What is the potentiometer?

The potentiometer is a knob whose value changes as you turn it.

It's handy when you want to make something a little, medium or a lot.

### What does it do?

* Adjusts brightness
* Changes the volume
* Helps control motor speed

### Words you might mix up

* **Resistance** — A property that affects how electricity flows.
* **Analog value** — A value that can change smoothly.

### Where does it plug in?

The potentiometer plugs into the **red ports 1 and 2** on the Pinoo Pi. The code on this page assumes the potentiometer is plugged into **Port 2**; if you plug it into Port 1, write `PORT_1A` instead of `PORT_2A` in the code. The LCD screen in the example plugs into **Port 8**.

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

float potansiyometre;

void setup() {
	Wire.setSDA(PORT_8B);  // LCD is on Port 8: route the I2C bus to Port 8
	Wire.setSCL(PORT_8A);
	lcd_I2C.init(); 
	lcd_I2C.backlight(); 
	pinMode(PORT_2A, INPUT);
	
	
	lcd_I2C.clear(); 
}

void loop() {
	
	
	potansiyometre = analogRead(PORT_2A);
	lcd_I2C.setCursor(0, 0); 
	lcd_I2C.print((String("Potentiometer: ") + String(potansiyometre))); 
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

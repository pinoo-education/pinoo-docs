---
icon: material/monitor
---

# What Is the LCD Screen? How Do You Use It?

![LCD Screen, highlighted on the Pinoo module chart](../assets/modul-lcd-ekran.jpg){ width="420" loading=lazy }

### What is the LCD screen?

The LCD screen is a screen used to show text and simple information.

It's very handy if you want to see the value you measure in your project.

### What does it do?

* Shows sensor data
* Writes messages
* Shows the system status on the screen

### Words you might mix up

* **LCD** — Liquid crystal display technology.
* **Screen line** — The horizontal area where the text appears.
* **I2C** — A way some screens talk to the board.

### Where does it plug in?

The LCD screen plugs into the **purple-green port 8** on the Pinoo Pi.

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

void setup() {
	Wire.setSDA(PORT_8B);  // LCD is on Port 8: route the I2C bus to Port 8
	Wire.setSCL(PORT_8A);
	lcd_I2C.init(); 
	lcd_I2C.backlight(); 
	
	
	lcd_I2C.clear(); 
	lcd_I2C.setCursor(0, 0); 
	lcd_I2C.print("hello"); 
}

void loop() {
	
	
	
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

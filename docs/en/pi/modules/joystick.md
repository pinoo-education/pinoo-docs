---
icon: material/gamepad-variant
---

# What Is the Joystick? How Do You Use It?

![Joystick, highlighted on the Pinoo module chart](../assets/modul-joystick.jpg){ width="420" loading=lazy }

### What is the joystick?

The joystick is an input module that lets you control direction. You can move it right, left, up and down.

Most joysticks also have a push button in the middle.

### What does it do?

* Controls direction
* Is used in game-like projects
* Helps you steer moving robots

### Words you might mix up

* **X axis** — Right and left movement.
* **Y axis** — Up and down movement.
* **Analog value** — A number that changes with how far you move it.

### Where does it plug in?

The joystick plugs into the **red-yellow ports 1 and 2** on the Pinoo Pi. The code on this page assumes the joystick is plugged into **Port 1**; if you plug it into Port 2, write `PORT_2A` and `PORT_2B` instead of `PORT_1A` and `PORT_1B` in the code. The LCD screen in the example plugs into **Port 8**.

![Pinoo Pi board](../assets/pinoo-pi-kart-resmi-2.png){ width="375" loading=lazy }
/// caption
Pinoo Pi board
///
### Using it with Pinoo Studio

You can control direction by reading the X and Y axis values of the joystick.

### Arduino IDE code

```cpp
//Pinoo Studio

#include <Wire.h>
#include <LiquidCrystal_I2C.h> 

LiquidCrystal_I2C lcd_I2C(0x27, 16, 2); 

float x;
float y;

void setup() {
	Wire.setSDA(PORT_8B);  // LCD is on Port 8: route the I2C bus to Port 8
	Wire.setSCL(PORT_8A);
	lcd_I2C.init(); 
	lcd_I2C.backlight(); 
	pinMode(PORT_1A, INPUT); 
	analogReadResolution(10); 
	pinMode(PORT_1B, INPUT); 
	
	
	lcd_I2C.clear(); 
}

void loop() {
	
	
	x = analogRead(PORT_1A);
	y = analogRead(PORT_1B);
	lcd_I2C.setCursor(0, 0); 
	lcd_I2C.print((String("x:") + String(x))); 
	lcd_I2C.setCursor(0, 1); 
	lcd_I2C.print((String("y:") + String(y))); 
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

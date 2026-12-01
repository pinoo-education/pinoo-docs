---
icon: material/gamepad-variant
---

# What Is the Joystick? How Do You Use It?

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

The joystick plugs into the **red-yellow ports 1 and 2** on the Pinoo Pi.
![Pinoo Pi board](../assets/pinoo-pi-kart-resmi-2.png){ width="375" loading=lazy }
/// caption
Pinoo Pi board
///
### Using it with Pinoo Studio

You can control direction by reading the X and Y axis values of the joystick.

### Arduino IDE code

```cpp
//Pinoo Studio

#include <LiquidCrystal_I2C.h> 

LiquidCrystal_I2C lcd_I2C(0x27, 16, 2); 

float x;
float y;

void setup() {
	lcd_I2C.init(); 
	lcd_I2C.backlight(); 
	pinMode(0 + 0, INPUT); 
	analogReadResolution(10); 
	pinMode(0 + 1, INPUT); 
	
	
	lcd_I2C.clear(); 
}

void loop() {
	
	
	x = analogRead(0 + 0);
	y = analogRead(0 + 1);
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

---
icon: material/ruler
---

# What Is the Ultrasonic Distance Sensor? How Do You Use It?

### What is the ultrasonic distance sensor?

This sensor measures how far away an object is. It does this with sound waves.

### What does it do?

* Detects obstacles
* Measures distance
* Helps robots find their way

### Words you might mix up

* **Ultrasonic** — High-pitched sound that human ears can't hear.
* **Trigger** — The pin the sensor sends the sound from.
* **Echo** — The pin that reads the sound coming back.

### Where does it plug in?

The ultrasonic distance sensor plugs into the **purple-green ports 3 and 8** on the Pinoo Pi.
![Pinoo Pi board](../assets/pinoo-pi-kart-resmi-2.png){ width="375" loading=lazy }
/// caption
Pinoo Pi board
///
### Arduino IDE code

```cpp
//Pinoo Studio

#include <LiquidCrystal_I2C.h> 

LiquidCrystal_I2C lcd_I2C(0x27, 16, 2); 
 float getDistance(int trig, int echo) 
 {  
     digitalWrite(trig, LOW);  
     delayMicroseconds(2); 
     digitalWrite(trig, HIGH); 
     delayMicroseconds(10); 
     digitalWrite(trig, LOW); 
     return pulseIn(echo, HIGH, 30000) / 58.0; 
  } 

float mesafe;

void setup() {
	lcd_I2C.init(); 
	lcd_I2C.backlight(); 
	pinMode(1, OUTPUT); 
	pinMode(0, INPUT); 
	
	
	lcd_I2C.clear(); 
}

void loop() {
	
	
	mesafe = getDistance(1, 0);
	lcd_I2C.setCursor(0, 0); 
	lcd_I2C.print((String("Distance: ") + String(mesafe))); 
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

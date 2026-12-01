---
icon: material/thermometer
---

# What Is the Temperature-Humidity Sensor? How Do You Use It?

![Temperature-Humidity Sensor, highlighted on the Pinoo module chart](../assets/modul-sicaklik-nem-sensoru.jpg){ width="420" loading=lazy }

### What is the temperature-humidity sensor?

This sensor measures the temperature and humidity of the air. You get two different pieces of information from one module.

### What does it do?

* Keeps track of the weather
* Measures the conditions around you
* Is used in smart greenhouse and classroom projects

### Words you might mix up

* **Temperature** — How hot or cold the surroundings are.
* **Humidity** — How much water vapor there is in the air.
* **Percent** — Showing the humidity value as a ratio.

### Where does it plug in?

The temperature-humidity sensor plugs into the **purple ports 3 to 8** on the Pinoo Pi. The code on this page assumes the sensor is plugged into **Port 3**; if you use another port, change `PORT_3` in the code. The LCD screen in the example plugs into **Port 8**.

![Pinoo Pi board](../assets/pinoo-pi-kart-resmi-2.png){ width="375" loading=lazy }
/// caption
Pinoo Pi board
///
### Arduino IDE code

```cpp
//Pinoo Studio

#include <Wire.h>
#include <LiquidCrystal_I2C.h> 
#include "DHT.h"

LiquidCrystal_I2C lcd_I2C(0x27, 16, 2); 
DHT dht_1(PORT_3, 11);

float sicaklik;
float nem;

void setup() {
	Wire.setSDA(PORT_8B);  // LCD is on Port 8: route the I2C bus to Port 8
	Wire.setSCL(PORT_8A);
	lcd_I2C.init(); 
	lcd_I2C.backlight(); 
	dht_1.begin();
	
	
	lcd_I2C.clear(); 
}

void loop() {
	
	
	sicaklik = dht_1.readTemperature();
	nem = dht_1.readHumidity();
	lcd_I2C.setCursor(0, 0); 
	lcd_I2C.print((String("Temp: ") + String(sicaklik))); 
	lcd_I2C.setCursor(0, 1); 
	lcd_I2C.print((String("Humidity: ") + String(nem))); 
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

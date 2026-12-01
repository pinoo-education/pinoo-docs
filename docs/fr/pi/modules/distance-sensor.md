---
icon: material/ruler
---

# Qu'est-ce que le capteur de distance à ultrasons ? Comment l'utiliser ?

### Qu'est-ce que le capteur de distance à ultrasons ?

Ce capteur mesure à quelle distance se trouve un objet. Il le fait avec des ondes sonores.

### À quoi ça sert ?

* Il détecte les obstacles
* Il mesure les distances
* Il aide les robots à trouver leur chemin

### Mots à ne pas confondre

* **Ultrason** — Un son très aigu que l'oreille humaine ne peut pas entendre.
* **Trigger** — La broche par laquelle le capteur envoie le son.
* **Echo** — La broche qui lit le son qui revient.

### Où le brancher ?

Le capteur de distance à ultrasons se branche sur les **ports violet-vert 3 et 8** de la Pinoo Pi.
![Carte Pinoo Pi](../assets/pinoo-pi-kart-resmi-2.png){ width="375" loading=lazy }
/// caption
Carte Pinoo Pi
///
### Code pour l'Arduino IDE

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


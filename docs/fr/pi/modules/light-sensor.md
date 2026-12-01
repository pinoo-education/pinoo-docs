---
icon: material/brightness-6
---

# Qu'est-ce que le capteur de luminosité ? Comment l'utiliser ?

### Qu'est-ce que le capteur de luminosité ?

Ce capteur mesure à quel point l'endroit est clair ou sombre. On l'appelle aussi LDR.

### À quoi ça sert ?

* Il permet de fabriquer une veilleuse
* Il permet de créer des projets qui réagissent à la lumière
* Il mesure la luminosité de l'endroit

### Mots à ne pas confondre

* **LDR** — Une résistance sensible à la lumière.
* **Valeur analogique** — Une valeur qui change quand la lumière augmente ou diminue.

### Où le brancher ?

Le capteur de luminosité se branche sur les **ports rouges 1 et 2** de la Pinoo Pi.
![Carte Pinoo Pi](../assets/pinoo-pi-kart-resmi-2.png){ width="375" loading=lazy }
/// caption
Carte Pinoo Pi
///
### Code pour l'Arduino IDE

```cpp
//Pinoo Studio

#include <LiquidCrystal_I2C.h> 

LiquidCrystal_I2C lcd_I2C(0x27, 16, 2); 

float ldr;

void setup() {
	lcd_I2C.init(); 
	lcd_I2C.backlight(); 
	pinMode(26, INPUT);
	
	
	lcd_I2C.clear(); 
}

void loop() {
	
	
	ldr = analogRead(26);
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


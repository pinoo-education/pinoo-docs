---
icon: material/water
---

# Qu'est-ce que le capteur de niveau d'eau ? Comment l'utiliser ?

### Qu'est-ce que le capteur de niveau d'eau ?

Le capteur de niveau d'eau détecte la quantité ou la hauteur de l'eau à un endroit.

Il t'aide à savoir s'il y a de l'eau dans un récipient, et s'il y en a peu ou beaucoup.

### À quoi ça sert ?

* Il vérifie s'il y a de l'eau
* Il permet de créer une alerte de débordement
* On l'utilise dans des projets de réservoir d'eau

### Mots à ne pas confondre

* **Niveau** — La hauteur de l'eau.
* **Valeur analogique** — La valeur change progressivement.

### Où le brancher ?

Le capteur de niveau d'eau se branche sur les **ports rouges 1 et 2** de la Pinoo Pi.
![Carte Pinoo Pi](../assets/pinoo-pi-kart-resmi-2.png){ width="375" loading=lazy }
/// caption
Carte Pinoo Pi
///
### Code pour l'Arduino IDE

```cpp
//Pinoo Studio

#include <LiquidCrystal_I2C.h> 

LiquidCrystal_I2C lcd_I2C(0x27, 16, 2); 

float suseviye;

void setup() {
	lcd_I2C.init(); 
	lcd_I2C.backlight(); 
	pinMode(26, INPUT);
	
	
	lcd_I2C.clear(); 
}

void loop() {
	
	
	suseviye = analogRead(26);
	lcd_I2C.setCursor(0, 0); 
	lcd_I2C.print((String("Niveau eau: ") + String(suseviye))); 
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


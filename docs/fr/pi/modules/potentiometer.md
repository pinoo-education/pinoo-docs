---
icon: material/knob
---

# Qu'est-ce que le potentiomètre ? Comment l'utiliser ?

### Qu'est-ce que le potentiomètre ?

Le potentiomètre est un bouton de réglage dont la valeur change quand tu le tournes.

Il est pratique quand tu veux régler quelque chose sur un peu, moyen ou beaucoup.

### À quoi ça sert ?

* Il règle la luminosité
* Il change le volume du son
* Il aide à contrôler la vitesse d'un moteur

### Mots à ne pas confondre

* **Résistance** — Une propriété qui freine plus ou moins le passage de l'électricité.
* **Valeur analogique** — Une valeur qui peut changer de façon continue.

### Où le brancher ?

Le potentiomètre se branche sur les **ports rouges 1 et 2** de la Pinoo Pi.
![Carte Pinoo Pi](../assets/pinoo-pi-kart-resmi-2.png){ width="375" loading=lazy }
/// caption
Carte Pinoo Pi
///
### Code pour l'Arduino IDE

```cpp
//Pinoo Studio

#include <LiquidCrystal_I2C.h> 

LiquidCrystal_I2C lcd_I2C(0x27, 16, 2); 

float potansiyometre;

void setup() {
	lcd_I2C.init(); 
	lcd_I2C.backlight(); 
	pinMode(26, INPUT);
	
	
	lcd_I2C.clear(); 
}

void loop() {
	
	
	potansiyometre = analogRead(26);
	lcd_I2C.setCursor(0, 0); 
	lcd_I2C.print((String("Potentiometre: ") + String(potansiyometre))); 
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


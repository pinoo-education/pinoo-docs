---
icon: material/knob
---

# Qu'est-ce que le potentiomètre ? Comment l'utiliser ?

![Potentiomètre, mis en évidence dans le tableau des modules Pinoo](../assets/modul-potansiyometre.jpg){ width="420" loading=lazy }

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

Le potentiomètre se branche sur les **ports rouges 1 et 2** de la Pinoo Pi. Le code de cette page suppose que le potentiomètre est branché sur le **port 2** ; si tu le branches sur le port 1, écris `PORT_1A` à la place de `PORT_2A` dans le code. L'écran LCD de l'exemple se branche sur le **port 8**.

![Carte Pinoo Pi](../assets/pinoo-pi-kart-resmi-2.png){ width="375" loading=lazy }
/// caption
Carte Pinoo Pi
///
### Code pour l'Arduino IDE

```cpp
//Pinoo Studio

#include <Wire.h>
#include <LiquidCrystal_I2C.h> 

LiquidCrystal_I2C lcd_I2C(0x27, 16, 2); 

float potansiyometre;

void setup() {
	Wire.setSDA(PORT_8B);  // LCD sur le port 8 : redirige la ligne I2C vers le port 8
	Wire.setSCL(PORT_8A);
	lcd_I2C.init(); 
	lcd_I2C.backlight(); 
	pinMode(PORT_2A, INPUT);
	
	
	lcd_I2C.clear(); 
}

void loop() {
	
	
	potansiyometre = analogRead(PORT_2A);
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


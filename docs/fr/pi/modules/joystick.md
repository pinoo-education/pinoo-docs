---
icon: material/gamepad-variant
---

# Qu'est-ce que le joystick ? Comment l'utiliser ?

### Qu'est-ce que le joystick ?

Le joystick est un module d'entrée qui te permet de choisir une direction. Tu peux le pousser à droite, à gauche, vers le haut et vers le bas.

La plupart des joysticks ont aussi, au milieu, un bouton sur lequel tu peux appuyer.

### À quoi ça sert ?

* Il permet de choisir une direction
* On l'utilise dans des projets qui ressemblent à des jeux
* Il aide à piloter des robots qui bougent

### Mots à ne pas confondre

* **Axe X** — Le mouvement vers la droite et vers la gauche.
* **Axe Y** — Le mouvement vers le haut et vers le bas.
* **Valeur analogique** — Un nombre qui change selon l'ampleur du mouvement.

### Où le brancher ?

Le joystick se branche sur les **ports rouge-jaune 1 et 2** de la Pinoo Pi.
![Carte Pinoo Pi](../assets/pinoo-pi-kart-resmi-2.png){ width="375" loading=lazy }
/// caption
Carte Pinoo Pi
///
### Utilisation avec Pinoo Studio

Avec le joystick, tu peux lire les valeurs des axes X et Y pour choisir une direction.

### Code pour l'Arduino IDE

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


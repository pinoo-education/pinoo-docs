---
icon: material/gamepad-variant
---

# Qu'est-ce que le joystick ? Comment l'utiliser ?

![Joystick, mis en évidence dans le tableau des modules Pinoo](../assets/modul-joystick.jpg){ width="420" loading=lazy }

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

Le joystick se branche sur les **ports rouge-jaune 1 et 2** de la Pinoo Pi. Le code de cette page suppose que le joystick est branché sur le **port 1** ; si tu le branches sur le port 2, écris `PORT_2A` et `PORT_2B` à la place de `PORT_1A` et `PORT_1B` dans le code. L'écran LCD de l'exemple se branche sur le **port 8**.

![Carte Pinoo Pi](../assets/pinoo-pi-kart-resmi-2.png){ width="375" loading=lazy }
/// caption
Carte Pinoo Pi
///
### Utilisation avec Pinoo Studio

Avec le joystick, tu peux lire les valeurs des axes X et Y pour choisir une direction.

### Code pour l'Arduino IDE

```cpp
//Pinoo Studio

#include <Wire.h>
#include <LiquidCrystal_I2C.h> 

LiquidCrystal_I2C lcd_I2C(0x27, 16, 2); 

float x;
float y;

void setup() {
	Wire.setSDA(PORT_8B);  // LCD sur le port 8 : redirige la ligne I2C vers le port 8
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


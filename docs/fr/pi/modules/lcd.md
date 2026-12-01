---
icon: material/monitor
---

# Qu'est-ce que l'écran LCD ? Comment l'utiliser ?

![Écran LCD, mis en évidence dans le tableau des modules Pinoo](../assets/modul-lcd-ekran.jpg){ width="420" loading=lazy }

### Qu'est-ce que l'écran LCD ?

L'écran LCD sert à afficher du texte et des informations simples.

Il est très pratique si tu veux voir la valeur que tu mesures dans ton projet.

### À quoi ça sert ?

* Il affiche les données des capteurs
* Il écrit des messages
* Il montre à l'écran l'état du système

### Mots à ne pas confondre

* **LCD** — Une technologie d'écran à cristaux liquides.
* **Ligne de l'écran** — La zone horizontale où le texte apparaît.
* **I2C** — La façon dont certains écrans communiquent avec la carte.

### Où le brancher ?

L'écran LCD se branche sur le **port violet-vert 8** de la Pinoo Pi.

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

void setup() {
	Wire.setSDA(PORT_8B);  // LCD sur le port 8 : redirige la ligne I2C vers le port 8
	Wire.setSCL(PORT_8A);
	lcd_I2C.init(); 
	lcd_I2C.backlight(); 
	
	
	lcd_I2C.clear(); 
	lcd_I2C.setCursor(0, 0); 
	lcd_I2C.print("bonjour"); 
}

void loop() {
	
	
	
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


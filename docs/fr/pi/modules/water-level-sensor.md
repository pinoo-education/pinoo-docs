---
icon: material/water
---

# Qu'est-ce que le capteur de niveau d'eau ? Comment l'utiliser ?

![Capteur de niveau d'eau, mis en évidence dans le tableau des modules Pinoo](../assets/modul-su-seviye-sensoru.jpg){ width="420" loading=lazy }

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

Le capteur de niveau d'eau se branche sur les **ports rouges 1 et 2** de la Pinoo Pi. Le code de cette page suppose que le capteur est branché sur le **port 2** ; si tu le branches sur le port 1, écris `PORT_1A` à la place de `PORT_2A` dans le code. L'écran LCD de l'exemple se branche sur le **port 8**.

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

float suseviye;

void setup() {
	Wire.setSDA(PORT_8B);  // LCD sur le port 8 : redirige la ligne I2C vers le port 8
	Wire.setSCL(PORT_8A);
	lcd_I2C.init(); 
	lcd_I2C.backlight(); 
	pinMode(PORT_2A, INPUT);
	
	
	lcd_I2C.clear(); 
}

void loop() {
	
	
	suseviye = analogRead(PORT_2A);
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


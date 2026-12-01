---
icon: material/brightness-6
---

# Qu'est-ce que le capteur de luminosité ? Comment l'utiliser ?

![Capteur de lumière, mis en évidence dans le tableau des modules Pinoo](../assets/modul-isik-siddeti-sensoru.jpg){ width="420" loading=lazy }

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

Le capteur de luminosité se branche sur les **ports rouges 1 et 2** de la Pinoo Pi. Le code de cette page suppose que le capteur est branché sur le **port 2** ; si tu le branches sur le port 1, écris `PORT_1A` à la place de `PORT_2A` dans le code. L'écran LCD de l'exemple se branche sur le **port 8**.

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

float ldr;

void setup() {
	Wire.setSDA(PORT_8B);  // LCD sur le port 8 : redirige la ligne I2C vers le port 8
	Wire.setSCL(PORT_8A);
	lcd_I2C.init(); 
	lcd_I2C.backlight(); 
	pinMode(PORT_2A, INPUT);
	
	
	lcd_I2C.clear(); 
}

void loop() {
	
	
	ldr = analogRead(PORT_2A);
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


---
icon: material/sprout
---

# Qu'est-ce que le capteur d'humidité du sol ? Comment l'utiliser ?

![Capteur d'humidité du sol, mis en évidence dans le tableau des modules Pinoo](../assets/modul-toprak-nem-sensoru.jpg){ width="420" loading=lazy }

### Qu'est-ce que le capteur d'humidité du sol ?

Le capteur d'humidité du sol mesure si la terre est mouillée ou sèche. Il est très utile dans les projets de plantes et de serre.

### À quoi ça sert ?

* Il indique quand arroser
* Il surveille l'état de la terre
* Il permet de créer des projets de plantes intelligentes

### Mots à ne pas confondre

* **Humidité** — La quantité d'eau.
* **Valeur analogique** — La valeur change petit à petit. Ce n'est pas seulement allumé ou éteint.

### Où le brancher ?

Le capteur d'humidité du sol se branche sur les **ports rouges 1 et 2** de la Pinoo Pi. Le code de cette page suppose que le capteur est branché sur le **port 2** ; si tu le branches sur le port 1, écris `PORT_1A` à la place de `PORT_2A` dans le code. L'écran LCD de l'exemple se branche sur le **port 8**.

![Carte Pinoo Pi](../assets/pinoo-pi-kart-resmi-2.png){ width="375" loading=lazy }
/// caption
Carte Pinoo Pi
///
!!! info "Info"

    Les ports rouges sont pour les modules analogiques. Ce capteur donne une valeur mesurée, donc il fonctionne en analogique.

### Code pour l'Arduino IDE

```cpp
//Pinoo Studio

#include <Wire.h>
#include <LiquidCrystal_I2C.h> 

LiquidCrystal_I2C lcd_I2C(0x27, 16, 2); 

float nem;

void setup() {
	Wire.setSDA(PORT_8B);  // LCD sur le port 8 : redirige la ligne I2C vers le port 8
	Wire.setSCL(PORT_8A);
	lcd_I2C.init(); 
	lcd_I2C.backlight(); 
	pinMode(PORT_2A, INPUT);
	
	
	lcd_I2C.clear(); 
}

void loop() {
	
	
	nem = analogRead(PORT_2A);
	lcd_I2C.setCursor(0, 0); 
	lcd_I2C.print((String("Humidite: ") + String(nem))); 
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


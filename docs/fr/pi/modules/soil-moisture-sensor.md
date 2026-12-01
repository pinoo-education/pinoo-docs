---
icon: material/sprout
---

# Qu'est-ce que le capteur d'humidité du sol ? Comment l'utiliser ?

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

Le capteur d'humidité du sol se branche sur les **ports rouges 1 et 2** de la Pinoo Pi.
![Carte Pinoo Pi](../assets/pinoo-pi-kart-resmi-2.png){ width="375" loading=lazy }
/// caption
Carte Pinoo Pi
///
!!! info "Info"

    Les ports rouges sont pour les modules analogiques. Ce capteur donne une valeur mesurée, donc il fonctionne en analogique.

### Code pour l'Arduino IDE

```cpp
//Pinoo Studio

#include <LiquidCrystal_I2C.h> 

LiquidCrystal_I2C lcd_I2C(0x27, 16, 2); 

float nem;

void setup() {
	lcd_I2C.init(); 
	lcd_I2C.backlight(); 
	pinMode(26, INPUT);
	
	
	lcd_I2C.clear(); 
}

void loop() {
	
	
	nem = analogRead(26);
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


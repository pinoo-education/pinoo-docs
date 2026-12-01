---
icon: material/thermometer
---

# Qu'est-ce que le capteur de température et d'humidité ? Comment l'utiliser ?

![Capteur de température et d'humidité, mis en évidence dans le tableau des modules Pinoo](../assets/modul-sicaklik-nem-sensoru.jpg){ width="420" loading=lazy }

### Qu'est-ce que le capteur de température et d'humidité ?

Ce capteur mesure la température et l'humidité de l'air. Avec un seul module, tu obtiens deux informations différentes.

### À quoi ça sert ?

* Il suit la météo
* Il mesure les conditions de l'endroit
* On l'utilise dans des projets de serre intelligente et de classe

### Mots à ne pas confondre

* **Température** — À quel point l'endroit est chaud ou froid.
* **Humidité** — La quantité de vapeur d'eau dans l'air.
* **Pourcentage** — La façon d'écrire l'humidité sous forme de proportion.

### Où le brancher ?

Le capteur de température et d'humidité se branche sur les **ports violets 3 à 8** de la Pinoo Pi. Le code de cette page suppose que le capteur est branché sur le **port 3** ; si tu utilises un autre port, change `PORT_3` dans le code. L'écran LCD de l'exemple se branche sur le **port 8**.

![Carte Pinoo Pi](../assets/pinoo-pi-kart-resmi-2.png){ width="375" loading=lazy }
/// caption
Carte Pinoo Pi
///
### Code pour l'Arduino IDE

```cpp
//Pinoo Studio

#include <Wire.h>
#include <LiquidCrystal_I2C.h> 
#include "DHT.h"

LiquidCrystal_I2C lcd_I2C(0x27, 16, 2); 
DHT dht_1(PORT_3, 11);

float sicaklik;
float nem;

void setup() {
	Wire.setSDA(PORT_8B);  // LCD sur le port 8 : redirige la ligne I2C vers le port 8
	Wire.setSCL(PORT_8A);
	lcd_I2C.init(); 
	lcd_I2C.backlight(); 
	dht_1.begin();
	
	
	lcd_I2C.clear(); 
}

void loop() {
	
	
	sicaklik = dht_1.readTemperature();
	nem = dht_1.readHumidity();
	lcd_I2C.setCursor(0, 0); 
	lcd_I2C.print((String("Temperature: ") + String(sicaklik))); 
	lcd_I2C.setCursor(0, 1); 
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


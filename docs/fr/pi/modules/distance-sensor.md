---
icon: material/ruler
---

# Qu'est-ce que le capteur de distance à ultrasons ? Comment l'utiliser ?

![Capteur de distance à ultrasons, mis en évidence dans le tableau des modules Pinoo](../assets/modul-ultrasonik-mesafe-sensoru.jpg){ width="420" loading=lazy }

### Qu'est-ce que le capteur de distance à ultrasons ?

Ce capteur mesure à quelle distance se trouve un objet. Il le fait avec des ondes sonores.

### À quoi ça sert ?

* Il détecte les obstacles
* Il mesure les distances
* Il aide les robots à trouver leur chemin

### Mots à ne pas confondre

* **Ultrason** — Un son très aigu que l'oreille humaine ne peut pas entendre.
* **Trigger** — La broche par laquelle le capteur envoie le son.
* **Echo** — La broche qui lit le son qui revient.

### Où le brancher ?

Le capteur de distance à ultrasons se branche sur les **ports violet-vert 3 et 8** de la Pinoo Pi. Le code de cette page suppose que le capteur est branché sur le **port 3** : trig est la **broche 3**, la deuxième broche du port 3, et echo est `PORT_3A` (broche 2). La distance mesurée s'affiche sur l'écran LCD branché sur le **port 8**.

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
 float getDistance(int trig, int echo)
 {
     digitalWrite(trig, LOW);
     delayMicroseconds(2);
     digitalWrite(trig, HIGH);
     delayMicroseconds(10);
     digitalWrite(trig, LOW);
     return pulseIn(echo, HIGH, 30000) / 58.0;
  }

float mesafe;

void setup() {
	Wire.setSDA(PORT_8B);  // LCD sur le port 8 : redirige la ligne I2C vers le port 8
	Wire.setSCL(PORT_8A);
	lcd_I2C.init();
	lcd_I2C.backlight();
	pinMode(3, OUTPUT);        // trig : 2e broche du port 3 (broche 3)
	pinMode(PORT_3A, INPUT);   // echo : port 3 (PORT_3A = broche 2)


	lcd_I2C.clear();
}

void loop() {


	mesafe = getDistance(3, PORT_3A);
	lcd_I2C.setCursor(0, 0);
	lcd_I2C.print((String("Distance: ") + String(mesafe)));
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


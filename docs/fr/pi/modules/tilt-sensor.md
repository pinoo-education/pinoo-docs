---
icon: material/angle-acute
---

# Qu'est-ce que le capteur d'inclinaison et de choc ? Comment l'utiliser ?

![Capteur d'inclinaison et de choc, mis en évidence dans le tableau des modules Pinoo](../assets/modul-egim-darbe-sensoru.jpg){ width="420" loading=lazy }

### Qu'est-ce que le capteur d'inclinaison et de choc ?

Ce capteur détecte quand il est penché, secoué ou cogné. Tu peux donc savoir si quelque chose a été secoué, s'est renversé ou s'est cogné.

### À quoi ça sert ?

* Il détecte les chutes
* Il repère les secousses
* Il donne des informations d'état dans les projets qui bougent

### Mots à ne pas confondre

* **Inclinaison** — Quand le capteur change d'orientation.
* **Choc** — Un coup ou une secousse soudaine.
* **Valeur numérique** — Elle se lit le plus souvent comme `0` ou `1`.

### Où le brancher ?

Le capteur d'inclinaison et de choc se branche sur les **ports violets 3 à 8** de la Pinoo Pi. Le code de cette page suppose que le capteur est branché sur le **port 3**. Branche un **module LED sur le port 4** : il s'allumera quand le capteur s'incline.

![Carte Pinoo Pi](../assets/pinoo-pi-kart-resmi-2.png){ width="375" loading=lazy }
/// caption
Carte Pinoo Pi
///
### Code pour l'Arduino IDE

```cpp
//Pinoo Studio

void setup() {
	pinMode(PORT_3, INPUT);
	pinMode(PORT_4, OUTPUT);
}

void loop() {
	if((digitalRead(PORT_3) == 1)) {
		digitalWrite(PORT_4, 1);
	} else {
		digitalWrite(PORT_4, 0);
	}
	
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


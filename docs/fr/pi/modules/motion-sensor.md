---
icon: material/motion-sensor
---

# Qu'est-ce que le capteur de mouvement ? Comment l'utiliser ?

![Capteur de mouvement, mis en évidence dans le tableau des modules Pinoo](../assets/modul-hareket-sensoru.jpg){ width="420" loading=lazy }

### Qu'est-ce que le capteur de mouvement ?

Le capteur de mouvement détecte s'il y a du mouvement dans un endroit. On appelle souvent ce module **capteur PIR**.

### À quoi ça sert ?

* Il détecte les mouvements
* Il permet de créer un éclairage automatique
* On l'utilise dans des projets de sécurité et d'alerte

### Mots à ne pas confondre

* **PIR** — Un capteur de mouvement qui détecte les changements de chaleur.
* **Infrarouge** — Une sorte de lumière proche de la chaleur, invisible pour les yeux.
* **Valeur numérique** — Elle se lit comme `1` s'il y a du mouvement et `0` s'il n'y en a pas.

### Où le brancher ?

Le module capteur de mouvement se branche sur les **ports violets 3 à 8** de la Pinoo Pi. Le code de cette page suppose que le capteur est branché sur le **port 3**. Branche un **module LED sur le port 4** : il s'allumera quand un mouvement est détecté.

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


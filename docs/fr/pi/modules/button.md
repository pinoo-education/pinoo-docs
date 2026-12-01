---
icon: material/gesture-tap-button
---

# Qu'est-ce que le module bouton ? Comment l'utiliser ?

![Le module bouton, mis en avant dans le tableau des modules Pinoo](../assets/modul-buton-modulu.jpg){ width="420" loading=lazy }

### Qu'est-ce que le module bouton ?

Le module bouton est un module d'entrée simple que tu commandes avec la main. Quand tu appuies dessus, il envoie un ordre à la carte.

### À quoi ça sert ?

* Il déclenche une action
* Il reçoit un ordre de l'utilisateur
* Il permet de créer des jeux et des projets interactifs

### Mots à ne pas confondre

* **Module d'entrée** — Il permet à la carte de recevoir une information de l'extérieur.
* **Valeur numérique** — Elle se lit en général comme `0` ou `1`.

### Où le brancher ?

Le module bouton se branche sur les **ports violets 3 à 8** de la Pinoo Pi. Le code de cette page suppose que le bouton est branché sur le **port 3**. Branche un **module LED sur le port 4** : il s'allumera quand tu appuies sur le bouton.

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


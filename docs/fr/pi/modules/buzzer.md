---
icon: material/volume-high
---

# Qu'est-ce que le module buzzer ? Comment l'utiliser ?

![Le module buzzer, mis en avant dans le tableau des modules Pinoo](../assets/modul-buzzer-modulu.jpg){ width="420" loading=lazy }

### Qu'est-ce que le module buzzer ?

Le module buzzer est un module de sortie qui fait du son. Dans les projets, on l'utilise pour produire de courts sons d'alerte.

### À quoi ça sert ?

* Il donne l'alarme
* Il te fait un retour sonore
* Il ajoute du son à un jeu ou à un projet

### Mots à ne pas confondre

* **Buzzer** — La pièce qui transforme un signal électrique en son.
* **Sortie numérique** — Une commande qui marche comme un interrupteur : allumé ou éteint.

### Où le brancher ?

Le module buzzer se branche sur les **ports violets 3 à 8** de la Pinoo Pi. Le code de cette page suppose que le buzzer est branché sur le **port 3** ; si tu utilises un autre port, change `PORT_3` dans le code (par exemple `PORT_5`).

![Carte Pinoo Pi](../assets/pinoo-pi-kart-resmi-2.png){ width="375" loading=lazy }
/// caption
Carte Pinoo Pi
///
### Code pour l'Arduino IDE

```cpp
//Pinoo Studio

void setup() {
	pinMode(PORT_3, OUTPUT);
}

void loop() {
	digitalWrite(PORT_3, 1);
	delay(1 * 1000);
	digitalWrite(PORT_3, 0);
	delay(1 * 1000);
	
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


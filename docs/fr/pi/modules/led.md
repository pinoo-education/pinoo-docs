---
icon: material/led-on
---

# Qu'est-ce que le module LED ? Comment l'utiliser ?

![Module LED, mis en évidence dans le tableau des modules Pinoo](../assets/modul-led-modulu.jpg){ width="420" loading=lazy }

### Qu'est-ce que le module LED ?

Le module LED est un module de sortie simple qui fait de la lumière. Quand l'électricité arrive, il s'allume. Quand l'électricité est coupée, il s'éteint.

### À quoi ça sert ?

* Il donne un signal d'alerte
* Il montre un état
* Il rend ton projet plus visible

### Mots à ne pas confondre

* **LED** — Une pièce électronique qui fait de la lumière.
* **Sortie numérique** — Une commande qui marche comme allumé ou éteint.

### Où le brancher ?

Le module LED se branche sur les **ports violets 3 à 8** de la Pinoo Pi. Le code de cette page suppose que la LED est branchée sur le **port 3** ; si tu utilises un autre port, change `PORT_3` dans le code (par exemple `PORT_5`).

![Carte Pinoo Pi](../assets/pinoo-pi-kart-resmi-2.png){ width="375" loading=lazy }
/// caption
Carte Pinoo Pi
///
!!! info "Info"

    Les ports violets sont pour les modules numériques. La LED fonctionne aussi de façon numérique.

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


---
icon: material/electric-switch
---

# Qu'est-ce que le relais ? Comment l'utiliser ?

### Qu'est-ce que le relais ?

Le relais permet d'allumer et d'éteindre des appareils plus puissants avec un petit signal.

Autrement dit, avec un ordre faible venant de la carte, tu peux contrôler un autre système à l'extérieur.

### À quoi ça sert ?

* Commander une lampe
* Commander un ventilateur
* Des projets d'automatisation

### Mots à ne pas confondre

* **Relais** — Une pièce qui fonctionne comme un interrupteur électrique.
* **Commutation** — Le fait d'allumer et d'éteindre.
* **Électroaimant** — Un objet qui se comporte comme un aimant quand l'électricité arrive.

### Où le brancher ?

Le module relais se branche sur les **ports violet-vert** de la Pinoo Pi. Le code de cette page suppose que le relais est branché sur le **port 3**.

![Carte Pinoo Pi](../assets/pinoo-pi-kart-resmi-2.png){ width="375" loading=lazy }
/// caption
Carte Pinoo Pi
///
!!! warning "Attention"

    Sois toujours très prudent quand tu utilises un relais avec des systèmes à forte puissance. Si besoin, demande l'aide d'un enseignant ou d'un spécialiste.

### Utilisation avec Pinoo Studio

Tu peux contrôler l'appareil branché en allumant et en éteignant la sortie du relais.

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


---
icon: material/engine
---

# 6. Ton premier moteur

Le point fort de Pinoo Moto, ce sont les moteurs. Maintenant, nous allons faire tourner un **moteur DC** en avant et en arrière.

!!! danger "Les moteurs ne marchent pas avec l'USB"

    Le câble USB alimente seulement la carte elle-même. Pour faire tourner les moteurs, tu dois brancher une alimentation externe (par exemple un boîtier de 4 piles AA) sur l'entrée **VM1 / VM2**.

## Branchement

<div class="pinoo-steps" markdown>

### Brancher le moteur

Branche le câble du moteur DC sur la prise blanche marquée **M1A**, dans le coin en haut à droite de la carte. Dans le code, cette prise s'appelle `MOTOR1`.

![Sorties moteur mises en évidence sur la carte Pinoo Moto](../assets/moto-kart-dc-motor-cikislari.jpg){ width="460" }

### Brancher l'alimentation externe

Visse le fil **rouge (+)** du boîtier de piles sur **VM1** et le fil **noir (−)** sur **GND**. Serre les vis avec un petit tournevis.

!!! warning "N'inverse pas les fils"

    Le rouge va toujours sur **VM1**, le noir toujours sur **GND**. Si tu n'es pas sûr, demande de l'aide à un adulte.

### Brancher la carte à l'ordinateur

Branche aussi le câble USB. Les deux peuvent rester branchés ensemble pendant le téléversement du code.

</div>

## Écrire et téléverser le code

```cpp title="IlkMotor.ino"
#include <Pinoo.h>

Pinoo_DcMotor motor(MOTOR1);   // La prise M1A en haut à droite

void setup() {
  motor.begin();
}

void loop() {
  motor.setSpeed(200);    // En avant (vitesse de 0 à 255)
  delay(2000);            // 2 secondes

  motor.stop();           // Stop
  delay(1000);

  motor.setSpeed(-200);   // En arrière (nombre négatif = sens inverse)
  delay(2000);

  motor.stop();
  delay(1000);
}
```

!!! info "Comment choisir la vitesse ?"

    `setSpeed(200)` fait tourner le moteur en avant. Plus le nombre est grand, plus il va vite (255 au maximum). Un nombre **négatif** (`-200`) fait tourner le moteur **en arrière**. `stop()` arrête le moteur.

## Que doit-il se passer ?

Le moteur tourne 2 secondes en avant, s'arrête 1 seconde, tourne 2 secondes en arrière, s'arrête 1 seconde, et recommence. :gear:

Bravo, tu as fait tourner ton premier moteur avec Pinoo Moto ! :partying_face: Te voilà un pas plus près de construire une voiture robot.

## Un problème ?

??? question "Le moteur ne tourne pas du tout"

    * Est-ce que l'alimentation externe est bien branchée sur VM1 ? Vérifie que les piles sont chargées.
    * Est-ce que le moteur est vraiment branché sur la prise **M1A** ? Si tu l'as branché sur une autre prise, écris le nom de cette prise dans le code ([Plan des canaux moteur](../motors/channel-map.md)).
    * Est-ce que la carte **Pinoo Moto** est sélectionnée ?

??? question "Le moteur tourne dans le mauvais sens"

    Pas de problème ! Échange les deux fils du moteur, ou inverse le signe des vitesses dans le code (`-200` au lieu de `200`).

## Et ensuite ?

<div class="grid cards" markdown>

-   :material-engine-outline:{ .lg } **Moteurs**

    ***

    Moteur pas à pas, servo et plan des canaux jusqu'à 8 moteurs.

    [:octicons-arrow-right-24: Utilisation des moteurs](../motors/index.md)

-   :material-toy-brick-outline:{ .lg } **Modules**

    ***

    Lumière, son, distance, température... Comment utiliser chaque module.

    [:octicons-arrow-right-24: Utiliser les modules](../modules/led.md)

-   :material-car-side:{ .lg } **Voiture robot**

    ***

    Un projet de voiture 4x4 que tu pilotes depuis ton téléphone en Bluetooth.

    [:octicons-arrow-right-24: Voiture 4x4 télécommandée en Bluetooth](../projects/bluetooth-4x4-car.md)

</div>

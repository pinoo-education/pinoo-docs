---
icon: material/information-outline
---

# Qu'est-ce que la Pinoo Moto ?

![](../assets/pinoo-moto-etiketli-1.png){ width="563" loading=lazy }

## Qu'est-ce que la Pinoo Moto ?

La Pinoo Moto est une carte de contrôle de moteurs avancée, conçue pour l'éducation, les prototypes et les projets de robotique. Elle permet de contrôler plusieurs moteurs depuis un seul endroit.

Comme elle utilise le même microcontrôleur que l'Arduino Uno, elle est totalement compatible avec l'univers Arduino.

### À quoi sert-elle ?

Avec la Pinoo Moto, tu peux :

* Piloter plusieurs moteurs : contrôler séparément, en même temps, 8 moteurs à courant continu ou 4 moteurs pas à pas. Tu peux aussi piloter des servomoteurs avec le même pilote (jusqu'à 16 canaux). Tu trouveras quel moteur est sur quel canal sur la page [Plan des canaux moteur](../motors/channel-map.md).
* Gérer différentes tensions : grâce aux lignes VM1 et VM2, tu peux alimenter en toute sécurité, en même temps, des moteurs qui fonctionnent avec des tensions différentes.
* Contrôler sans fil : avec la puce Bluetooth intégrée (JDY-23) ou l'entrée pour module Wi-Fi externe (ESP-01), tu peux piloter tes projets à distance.
* Brancher facilement des modules : grâce aux ports RJ11, tu branches les capteurs et modules Pinoo et ils fonctionnent tout de suite, sans fouillis de câbles.

### Composants importants et mots à connaître

* TB6612 : le circuit pilote de moteur, présent 4 fois sur la carte, qui fait tourner les moteurs avec un bon rendement.
* PCA9685 : le pilote de moteur à 16 canaux de la carte. Il produit les canaux pour les moteurs à courant continu, les moteurs pas à pas et les servomoteurs.
* Port RJ11 : les 4 ports numérotés qui te permettent de brancher rapidement les modules Pinoo.
* LED RVB NeoPixel : 2 LED adressables, faites de rouge, de vert et de bleu, que tu peux utiliser comme voyants ou pour des effets lumineux.
* Buzzer passif : le composant sonore intégré qui te permet de produire des signaux sonores et des mélodies.
* Type-C : la prise qui te permet d'alimenter la carte et d'y téléverser du code, de façon moderne et pratique.

#### Le principe est simple :

* Tu branches l'alimentation et les moteurs.
* Tu fais interagir la carte avec des modules ou des capteurs Pinoo.
* Avec le code que tu écris, tu gères tout un système de moteurs depuis une seule carte.

#### Comment l'utiliser ?

1. Branche tes moteurs et les modules Pinoo dont tu as besoin sur la carte.
2. Alimente la carte par le Type-C ou par une source d'alimentation externe.
3. Ouvre l'Arduino IDE ou un autre éditeur de code compatible.
4. Écris ton code et téléverse-le sur ta carte.
5. Fais bouger ton robot avec le Bluetooth ou par câble.

**Étape suivante :** [Plan de la carte Pinoo Moto](board-map.md)

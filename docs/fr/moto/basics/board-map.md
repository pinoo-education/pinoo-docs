---
icon: material/map-outline
---

# Plan de la carte Pinoo Moto

Cette page montre d'un seul coup d'œil où se trouve chaque branchement de la carte Pinoo Moto et à quelle broche il est relié. Si tu y jettes un œil avant de brancher un module ou d'écrire du code, tu éviteras de le brancher sur le mauvais port.

***

## 1. Qu'y a-t-il sur la carte ?

![Carte Pinoo Moto avec étiquettes](../assets/pinoo-moto-etiketli-1.png){ width="563" loading=lazy }

* **4 ports RJ11 :** pour brancher les capteurs et les modules qui fonctionnent tout de suite, sans fouillis de câbles.
* **Sorties moteur :** 8 moteurs à courant continu, 4 moteurs pas à pas ou jusqu'à 16 canaux de servomoteur. Pour les détails, regarde la page [Plan des canaux moteur](../motors/channel-map.md).
* **Entrées d'alimentation des moteurs (VM1 / VM2) :** pour alimenter les moteurs séparément du circuit logique de la carte.
* **Composants intégrés :** LED utilisateur, buzzer passif, 2 LED RVB et puce Bluetooth.
* **Supports :** support ESP-01 pour le Wi-Fi externe.
* **Prise Type-C :** pour alimenter la carte et téléverser du code.

***

## 2. Plan des ports et des broches

![Plan des ports et des broches de la Pinoo Moto](../assets/moto-kapi-ve-pin-haritasi-1.svg)

Dans le code, tu utilises chaque port avec les noms `DOOR1`, `DOOR2`, `DOOR3` et `DOOR4`. Tu n'as jamais besoin d'écrire les numéros de broches : le Pinoo SDK s'en occupe pour toi.

| Port                 | Couleur         | pin4     | pin2     | Type                            |
| -------------------- | --------------- | -------- | -------- | ------------------------------- |
| **Port 1** (`DOOR1`) | Violet / Vert   | D12      | D13      | Numérique, double signal        |
| **Port 2** (`DOOR2`) | Violet / Vert   | D10      | D11      | Numérique + PWM, double signal  |
| **Port 3** (`DOOR3`) | Rouge / Jaune   | A6       | A7       | Entrée analogique seulement     |
| **Port 4** (`DOOR4`) | Rouge / Blanc   | A4 (SDA) | A5 (SCL) | I2C + entrée analogique         |

!!! info "Info"

    **Que veulent dire numérique, analogique et I2C ?**

    * **Numérique :** un signal à deux états, comme allumé ou éteint. Des modules comme la LED, le bouton ou le capteur de mouvement l'utilisent.
    * **Analogique :** la valeur change petit à petit. On l'utilise pour mesurer, par exemple, la luminosité ou l'humidité du sol.
    * **I2C :** une façon de communiquer où plusieurs appareils peuvent parler sur les deux mêmes fils. L'écran LCD l'utilise.

!!! warning "Attention"

    * Le **port 3** ne fait que lire en analogique. Les broches A6 et A7 ne peuvent pas servir de sortie numérique : les modules numériques comme la LED ou le bouton ne s'y branchent donc pas.
    * Le **port 4** est la ligne I2C. Le pilote de moteur (PCA9685) utilise aussi cette ligne. Les modules numériques (LED, bouton, capteur de mouvement, etc.) ne peuvent pas se brancher sur le port 4.
    * **La pin2 du port 1 (D13)** est la même broche que la LED utilisateur de la carte. Si un module qui utilise la pin2, comme le capteur à ultrasons, est branché sur le port 1, la LED de la carte clignote très vite : c'est normal.

***

## 3. Quel module se branche sur quel port ?

![Tableau de compatibilité entre modules et ports](../assets/moto-modul-kapi-uyumu-1.svg)

Si tu déclares un module sur un port du mauvais type, le Pinoo SDK te donne une erreur pendant la compilation du code. Tu trouveras ce que veulent dire les messages d'erreur sur la page [Dépannage](../troubleshooting.md).

***

## 4. Composants intégrés

| Composant                  | Broche  | Dans le code            |
| -------------------------- | ------- | ----------------------- |
| LED utilisateur            | D13     | `PINOO_INTERNAL_LED`    |
| Buzzer passif              | D8      | `PINOO_INTERNAL_BUZZER` |
| LED RVB (2, NeoPixel)      | D9      | `PINOO_INTERNAL_RGB`    |
| Bluetooth (JDY-23)         | D0 / D1 | `Pinoo_Bluetooth`       |
| Support ESP-01             | D0 / D1 | ,                       |

!!! warning "Attention"

    Le Bluetooth, le support ESP-01 et l'USB partagent la même ligne série (D0 / D1). Quand l'ESP-01 est branché, on ne peut pas téléverser de code sur la carte : retire l'ESP-01 avant de téléverser.

La Pinoo Moto **n'a pas de récepteur IR, de bouton ni de capteur de lumière intégrés.**

***

## 5. Broches libres (Jumper)

Sur le bord de la carte, il y a aussi des broches libres que tu peux utiliser directement :

* Analogiques : `A0`, `A1`, `A2`, `A3`
* Numériques : `D2`, `D3`, `D4`, `D5`, `D6`, `D7`

***

## 6. Vérifie que tu as choisi la bonne carte

Dans l'Arduino IDE, avant de téléverser le code, **Outils > Carte > Pinoo AVR Boards > Pinoo Moto** (**Tools > Board > Pinoo AVR Boards > Pinoo Moto**) doit être sélectionné. Si tu choisis une carte générale « Arduino Uno », le code ne se compile pas et affiche l'erreur `Pinoo.h: No such file or directory`. Si tu choisis **Pinoo ONE**, le code se compile, mais le SDK croit que la carte est une Pinoo ONE et les canaux moteur ne fonctionnent pas. Pour l'installation, regarde la page [Bibliothèque Pinoo Boards](pinoo-boards-library.md).

***

## Étape suivante

* [Plan des canaux moteur](../motors/channel-map.md)
* [Utiliser les modules](../modules/led.md)

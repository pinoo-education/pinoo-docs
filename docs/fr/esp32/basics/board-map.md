---
icon: material/map-outline
---

# Plan de la carte Pinoo ESP32

Cette page te montre d'un seul coup d'œil où se trouve chaque connexion sur la carte Pinoo ESP32 et à quelle broche elle est reliée. Jeter un œil ici avant de brancher un module ou d'écrire du code t'évite de le brancher sur le mauvais port.

***

## 1. Qu'y a-t-il sur la carte ?

![Carte Pinoo ESP32 (Shield V1.2)](../assets/pinoo-esp32-v1-2.png){ width="563" loading=lazy }

* **ESP32-WROOM-32D :** le microcontrôleur, qui contient lui-même le Wi-Fi et le Bluetooth. Pas besoin de module en plus pour se connecter à Internet.
* **10 ports RJ11 :** pour brancher les capteurs et les modules en prêt-à-l'emploi, sans fouillis de câbles.
* **Pilote de moteurs (L293D) :** il fait tourner 2 moteurs à courant continu ou 1 moteur pas à pas.
* **Composants intégrés :** LED utilisateur, 2 LED RVB et récepteur infrarouge (IR).
* **Prise USB :** pour alimenter la carte et téléverser le code.
* **Boutons BOOT et EN :** utilisés pendant le téléversement du code et pour redémarrer la carte.

***

## 2. Plan des ports et des broches

Dans le code, tu utilises chaque port avec les noms `DOOR1` … `DOOR10`. Pas besoin d'écrire les numéros de broches : le Pinoo SDK s'en occupe pour toi.

| Port | Couleur | pin4 | pin2 | Alimentation | Type |
| --- | --- | --- | --- | --- | --- |
| **Port 1** (`DOOR1`) | Violet | D16 | – | 5V | Numérique + PWM, un signal |
| **Port 2** (`DOOR2`) | Violet | D17 | – | 5V | Numérique + PWM, un signal |
| **Port 3** (`DOOR3`) | Violet / Vert | D18 | D19 | 5V | Numérique + PWM, deux signaux |
| **Port 4** (`DOOR4`) | Violet / Vert | D5 | D23 | 5V | Numérique + PWM, deux signaux |
| **Port 5** (`DOOR5`) | Violet / Rouge | D36 | D39 | 5V | **Entrée seulement**, deux analogiques |
| **Port 6** (`DOOR6`) | Rouge, Violet, Vert, Jaune | D27 | D14 | 3,3V | Numérique + analogique, deux signaux |
| **Port 7** (`DOOR7`) | Rouge, Violet, Vert, Jaune | D25 | D26 | 5V | Numérique + analogique, deux signaux |
| **Port 8** (`DOOR8`) | Rouge, Violet, Vert, Jaune | D32 | D33 | 3,3V | Numérique + analogique, deux signaux |
| **Port 9** (`DOOR9`) | Rouge / Violet | D34 | D35 | 5V | **Entrée seulement**, deux analogiques |
| **Port 10** (`DOOR10`) | Rouge / Blanc | D21 (SDA) | D22 (SCL) | 5V | I2C |

!!! info "Info"

    **Que disent les couleurs ?** Le violet et le vert indiquent un signal numérique, le rouge et le jaune un signal analogique, le rouge et le blanc la ligne I2C. Les ports à quatre couleurs (6, 7, 8) peuvent servir en numérique comme en analogique. C'est le même langage de couleurs que sur la Pinoo Moto.

!!! info "Info"

    **Que veulent dire numérique, analogique et I2C ?**

    * **Numérique :** un signal à deux états, comme allumé ou éteint. Il est utilisé par des modules comme la LED, le bouton ou le capteur de mouvement.
    * **Analogique :** la valeur change progressivement. On l'utilise pour des mesures comme le niveau de lumière ou l'humidité du sol. Le Pinoo SDK convertit la lecture analogique de l'ESP32 dans la même plage que les autres cartes Pinoo (0–1023).
    * **I2C :** une façon de communiquer où plusieurs appareils peuvent parler sur les deux mêmes fils. L'écran LCD l'utilise.

!!! warning "Attention"

    * **Les ports 5 et 9 peuvent seulement lire.** Les broches de ces ports (D34, D35, D36, D39) ne peuvent pas servir de sortie. Les modules de sortie comme la LED ou le buzzer ne s'y branchent pas. Ils conviennent aux modules d'entrée comme le bouton, le capteur d'inclinaison ou de mouvement, et aux modules analogiques comme le capteur de lumière ou le potentiomètre.
    * **Quand le Wi-Fi est allumé, on ne peut pas faire de lecture analogique sur les ports 6 et 7.** Ces ports sont reliés au deuxième convertisseur analogique de l'ESP32 (ADC2), et le Wi-Fi utilise ce convertisseur. Dans les projets connectés à Internet (IoT), branche tes capteurs analogiques sur le **port 5, 8 ou 9**.
    * **Les ports 6 et 8 donnent 3,3V au module**, les autres ports donnent 5V.

***

## 3. Quel module sur quel port ?

| Type de module | Exemples | Ports possibles |
| --- | --- | --- |
| Sortie numérique | LED, buzzer, LED RVB, température-humidité | 1, 2, 3, 4, 6, 7, 8 |
| Entrée numérique | Bouton, mouvement (PIR), inclinaison et choc | 1, 2, 3, 4, 5, 6, 7, 8, 9 |
| Numérique à deux signaux | Distance à ultrasons | 3, 4, 6, 7, 8 |
| Analogique | Lumière (LDR), potentiomètre, humidité du sol, niveau d'eau | 5, 6, 7, 8, 9 (5, 8, 9 quand le Wi-Fi est allumé) |
| Double analogique | Joystick, suivi de ligne | 6, 7, 8 (8 quand le Wi-Fi est allumé) |
| I2C | Écran LCD | 10 |

Si tu déclares un module sur un port du mauvais type, le Pinoo SDK t'affiche une erreur au moment de la compilation du code.

***

## 4. Composants intégrés

| Composant | Broche | Utilisation dans le code |
| --- | --- | --- |
| LED utilisateur | D13 | `PINOO_INTERNAL_LED` |
| LED RVB (2, NeoPixel) | D13 | `PINOO_INTERNAL_RGB` (LED 0 = RGB1, LED 1 = RGB2) |
| Récepteur infrarouge (IR) | D12 | `PINOO_INTERNAL_IR` |

!!! warning "La LED utilisateur et les LED RVB partagent une broche"
    La LED utilisateur et les deux LED RVB (marquées RGB D13.1 et D13.2 sur la carte) sont toutes reliées à la broche D13. N'utilise pas `Pinoo_Led(PINOO_INTERNAL_LED)` et `Pinoo_RgbLed` dans le même programme : allumer et éteindre la LED perturbe les données envoyées aux LED RVB. Si tu utilises les LED RVB, utilise seulement `Pinoo_RgbLed`.

La Pinoo ESP32 **n'a pas de buzzer intégré, ni de bouton intégré, ni de capteur de lumière intégré.** Pour le son, tu peux brancher un module buzzer sur un port.

***

## 5. Sorties moteur

Le pilote de moteurs L293D de la carte peut faire tourner deux moteurs à courant continu ou un moteur pas à pas.

| Sortie | Broches | Utilisation dans le code |
| --- | --- | --- |
| Moteur 1 | D0, D2 | `Pinoo_DcMotor` |
| Moteur 2 | D4, D15 | `Pinoo_DcMotor` |
| Moteur pas à pas | D0, D2, D15, D4 (les deux sorties moteur au complet, ordre des bobines comme sur l'étiquette de la carte) | `Pinoo_Stepper` |

Comme le moteur pas à pas utilise les deux sorties moteur à courant continu ensemble, on ne peut pas faire fonctionner les deux en même temps.

***

## 6. Vérifie que tu as choisi la bonne carte

Avant de téléverser le code dans l'Arduino IDE, **Outils > Carte > Pinoo ESP32 Boards > Pinoo ESP32** (**Tools > Board > Pinoo ESP32 Boards > Pinoo ESP32**) doit être sélectionné. Pour l'installation, regarde la page [4. Installer l'Arduino IDE](../quick-start/install.md).

***

## Étape suivante

* [Qu'est-ce que la carte Pinoo ESP32 ?](what-is-pinoo-esp32.md)
* [Utiliser les modules](../modules/led.md)

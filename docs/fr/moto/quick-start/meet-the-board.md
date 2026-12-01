---
icon: material/developer-board
---

# 1. Découvre ta carte

D'abord, regardons ta carte de près. Pose-la sur la table, **dans le sens où tu peux lire les inscriptions**. Compare-la avec l'image ci-dessous.

![Carte Pinoo Moto](../assets/pinoo-moto-etiketli-1.png){ width="460" }
/// caption
La carte Pinoo Moto (V1.1)
///

## Qu'y a-t-il sur la carte ?

| | Élément | À quoi ça sert ? |
| --- | --- | --- |
| :material-chip: | **Microcontrôleur (la puce carrée noire)** | Le cerveau de la carte. Il exécute le code que tu écris. C'est la même puce que sur l'Arduino Uno (ATmega328P). |
| :material-usb-port: | **Prise USB-C** | La prise dans le coin en bas à gauche. Tu brancheras la carte à l'ordinateur **par cette prise**. Le code passe par là, et la carte reçoit aussi son électricité par là. |
| :material-numeric-1-box-multiple: | **4 ports de couleur** | Les prises numérotées sur le bord du bas. Tu y branches les modules avec un câble. |
| :material-engine: | **4 pilotes de moteur et prises blanches** | Les quatre blocs sur le bord du haut. Chacun fait tourner deux moteurs DC ou un moteur pas à pas. Les moteurs se branchent sur les prises blanches. |
| :material-power-plug: | **Entrée d'alimentation VM1 / VM2** | Le bornier vert à vis sur le côté gauche. L'énergie des moteurs arrive par là (piles ou adaptateur). |
| :material-axis-arrow: | **Broches servo** | La rangée de broches jaune-rouge-noir au milieu. Tu peux y brancher jusqu'à 16 servos. |
| :material-palette: | **2 lumières de couleur (RGB1, RGB2)** | Les deux petites lumières sur le bord droit. Elles peuvent s'allumer dans la couleur de ton choix. Ton premier code va les allumer. |
| :material-volume-high: | **Buzzer** | Le carré noir entre les deux lumières. Il fait du son. |
| :material-bluetooth: | **Module Bluetooth** | Le module bleu au milieu. Il sert à parler avec un téléphone. |

## Que disent les ports de couleur ?

Chaque port porte un **numéro** et des **couleurs**. Les couleurs indiquent quel module peut se brancher sur ce port :

| Port | Couleur | Signification | Exemples de modules |
| --- | --- | --- | --- |
| **1 et 2** | <span class="pinoo-renk" style="background:#8a1538"></span> **Violet** et <span class="pinoo-renk" style="background:#2e9e3e"></span> **vert** | **Numérique** : allumé ou éteint | LED, bouton, buzzer, capteur de mouvement, capteur de distance à ultrasons |
| **3** | <span class="pinoo-renk" style="background:#e02020"></span> **Rouge** et <span class="pinoo-renk" style="background:#f4d000"></span> **jaune** | **Analogique** : la valeur change progressivement | Capteur de lumière, potentiomètre, humidité du sol, joystick |
| **4** | <span class="pinoo-renk" style="background:#e02020"></span> **Rouge** et <span class="pinoo-renk" style="background:#ffffff;border:1px solid #999"></span> **blanc** | **I2C** : des modules intelligents comme les écrans | Écran LCD |

Les modules ont les mêmes étiquettes de couleur. **Si toutes les couleurs de l'étiquette du module sont aussi sur le port**, le module peut s'y brancher.

!!! example "Facile à retenir"

    **Violet = allumer/éteindre** (allumer une lumière, appuyer sur un bouton). **Rouge = mesurer** (quelle luminosité, quelle humidité).

Pour la liste complète des ports, regarde la page [Plan de la carte Pinoo Moto](../basics/board-map.md). Pour l'instant, c'est tout ce que tu dois savoir !

[:material-arrow-right-circle: Étape suivante : 2. Installer l'Arduino IDE](install.md){ .md-button .md-button--primary }

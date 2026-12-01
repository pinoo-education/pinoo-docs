---
icon: material/developer-board
---

# 1. Découvre ta carte

D'abord, regardons ta carte de près. Pose-la sur la table **de façon à pouvoir lire ce qui est écrit dessus**. Compare-la avec l'image ci-dessous.

![Carte Pinoo ESP32](../assets/pinoo-esp32-v1-2.png){ width="460" }
/// caption
Carte Pinoo ESP32 (Shield V1.2)
///

## Qu'y a-t-il sur la carte ?

| | Élément | À quoi ça sert ? |
| --- | --- | --- |
| :material-chip: | **ESP32 (le carré doré au milieu)** | Le cerveau de la carte. Il exécute le code que tu écris. Il contient aussi le Wi-Fi et le Bluetooth, donc il peut se connecter à Internet. |
| :material-usb-port: | **Prise micro-USB** | La petite prise sous l'ESP32. Tu brancheras la carte à l'ordinateur **par cette prise**. Le code passe par là, et la carte reçoit aussi son électricité par là. |
| :material-numeric-1-box-multiple: | **10 ports de couleur** | Les prises numérotées sur deux bords de la carte. Tu y branches les modules avec un câble. |
| :material-palette: | **2 lumières de couleur (LED RVB)** | Deux petites lumières marquées « RGB » en haut de la carte. Elles peuvent s'allumer dans la couleur de ton choix. Ton premier code va les allumer. |
| :material-led-on: | **LED utilisateur** | Une petite lumière marquée « USER LED » dans le coin supérieur. |
| :material-remote: | **Récepteur infrarouge (IR)** | Il lit les signaux d'une télécommande, comme une télévision. |
| :material-engine: | **Sorties moteur** | Les prises blanches en haut. Tu peux y brancher des moteurs et construire une voiture. |
| :material-gesture-tap-button: | **Boutons BOOT et EN** | Deux petits boutons sous l'ESP32. EN redémarre la carte. Nous n'utiliserons BOOT que si le code ne se téléverse pas. |

## Que disent les ports de couleur ?

Chaque port porte un **numéro** et des **couleurs**. Les couleurs indiquent quels modules peuvent s'y brancher :

| Couleur | Signification | Exemples de modules |
| --- | --- | --- |
| <span class="pinoo-renk" style="background:#8a1538"></span> **Violet** | **Numérique** : allumé ou éteint, deux états seulement | LED, bouton, buzzer, capteur de mouvement |
| <span class="pinoo-renk" style="background:#8a1538"></span> **Violet** et <span class="pinoo-renk" style="background:#2e9e3e"></span> **vert** | **Numérique à deux signaux** | Capteur de distance à ultrasons |
| <span class="pinoo-renk" style="background:#e02020"></span> **Rouge** | **Analogique** : la valeur change progressivement | Capteur de lumière, potentiomètre, humidité du sol |
| <span class="pinoo-renk" style="background:#e02020"></span> **Rouge** et <span class="pinoo-renk" style="background:#f4d000"></span> **jaune** | **Double analogique** : lit deux valeurs à la fois | Joystick, suivi de ligne |
| <span class="pinoo-renk" style="background:#e02020"></span> **Rouge** et <span class="pinoo-renk" style="background:#ffffff;border:1px solid #999"></span> **blanc** | **I2C** : des modules intelligents comme les écrans | Écran LCD (port 10) |

Les modules ont les mêmes étiquettes de couleur. **Si toutes les couleurs de l'étiquette du module sont aussi sur le port**, le module peut s'y brancher. Par exemple, l'étiquette du joystick est rouge et jaune : il se branche donc sur le port 6, 7 ou 8, qui ont du rouge et du jaune.

!!! example "Facile à retenir"

    **Violet = allumer/éteindre** (allumer une lumière, appuyer sur un bouton). **Rouge = mesurer** (quelle luminosité, quelle humidité).

!!! warning "Attention aux ports 5 et 9"

    Ces deux ports **peuvent seulement lire**. Tu peux y brancher un bouton ou un capteur, mais **les modules qui ont besoin que la carte leur envoie de l'électricité, comme une LED ou un buzzer, n'y fonctionnent pas**. Si tu veux allumer une lumière, choisis un autre port.

Pour la liste complète des ports, regarde la page [Plan de la carte Pinoo ESP32](../basics/board-map.md). C'est tout ce qu'il faut savoir pour l'instant !

[:material-arrow-right-circle: Étape suivante : 2. Premier code avec des blocs](blocks.md){ .md-button .md-button--primary }

---
icon: material/developer-board
---

# 1. Découvre ta carte

D'abord, regardons ta carte de près et comparons-la avec le schéma ci-dessous.

![Schéma de la carte Pinoo Pi](../assets/pinoo-pi-sema.png)
/// caption
Schéma de la carte Pinoo Pi (HAT pour Raspberry Pi)
///

## Qu'y a-t-il sur la carte ?

| | Élément | À quoi ça sert ? |
| --- | --- | --- |
| :material-chip: | **Microcontrôleur RP2040** | Le cerveau de la carte. C'est lui qui fait fonctionner les modules, les moteurs et les lumières. |
| :material-numeric-1-box-multiple: | **8 ports de couleur** | Les prises numérotées sur les bords de la carte. Tu y branches les modules avec un câble. |
| :material-power-plug: | **Entrée d'alimentation DC** | La prise ronde sur le côté de la carte. L'adaptateur **9V–12V** se branche ici. |
| :material-engine: | **Entrées moteur et moteur pas à pas** | Les prises blanches au milieu. Tu y branches un moteur DC ou un moteur pas à pas. |
| :material-palette: | **LED RVB** | La lumière de couleur sur la carte. |
| :material-volume-high: | **Buzzer** | La pièce ronde et noire sur la carte. Elle fait du bruit. |
| :material-raspberry-pi: | **Connecteur GPIO** | Le long connecteur en dessous. C'est par là que la Pinoo Pi se branche sur le Raspberry Pi. |

## Que disent les ports de couleur ?

| Port | Couleur | Signification | Exemples de modules |
| --- | --- | --- | --- |
| **1 et 2** | <span class="pinoo-renk" style="background:#e02020"></span> **Rouge** et <span class="pinoo-renk" style="background:#f4d000"></span> **jaune** | **Analogique**, à deux broches : la valeur change progressivement | Capteur de lumière, potentiomètre, humidité du sol, joystick |
| **3 et 8** | <span class="pinoo-renk" style="background:#8a1538"></span> **Violet** et <span class="pinoo-renk" style="background:#2e9e3e"></span> **vert** | **Numérique**, à deux broches | Capteur de distance à ultrasons, écran LCD (port 8) |
| **4, 5, 6 et 7** | <span class="pinoo-renk" style="background:#8a1538"></span> **Violet** | **Numérique** : allumé ou éteint | LED, bouton, buzzer, capteur de mouvement |

Les modules ont les mêmes étiquettes de couleur. **Si toutes les couleurs de l'étiquette du module sont aussi sur le port**, le module peut s'y brancher.

!!! example "Facile à retenir"

    **Violet = allumer/éteindre** (allumer une lumière, appuyer sur un bouton). **Rouge = mesurer** (quelle luminosité, quelle humidité).

Pour plus de détails, regarde la page [Plan de la carte Pinoo Pi](../modules/board-map.md).

[:material-arrow-right-circle: Étape suivante : 2. Installer Pinoo OS](install-os.md){ .md-button .md-button--primary }

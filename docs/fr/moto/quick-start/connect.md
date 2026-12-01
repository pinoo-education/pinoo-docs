---
icon: material/usb
---

# 3. Brancher la carte

Nous allons maintenant brancher ta carte à l'ordinateur avec le câble et dire à l'Arduino IDE : « nous allons travailler avec cette carte ».

<div class="pinoo-steps" markdown>

### Brancher le câble

1. Branche un bout du câble USB-C dans la **prise USB-C** dans le coin en bas à gauche de la carte. L'USB-C n'a pas de sens : la fiche rentre dans les deux sens.
2. Branche l'autre bout dans un port USB de ton ordinateur.

La lumière **POWER** sur le bord du bas de la carte va s'allumer. Cela veut dire que la carte reçoit de l'électricité. :zap:

!!! warning "Le bon câble, c'est important"

    Certains câbles ne font que charger et ne transfèrent pas de données. Si la lumière de la carte est allumée mais que l'ordinateur ne voit pas la carte à l'étape suivante, **essaie un autre câble**.

### Choisir ta carte

Dans l'Arduino IDE, va dans **Outils > Carte > Pinoo AVR Boards > Pinoo Moto**.

!!! danger "Ne choisis pas la mauvaise carte"

    La liste contient aussi des cartes comme « Arduino Uno » ou « Pinoo ONE ». Ne les choisis pas ; prends toujours **Pinoo Moto**. Sinon, les sorties moteur (`MOTOR1`…) et les noms des ports (`DOOR1`…) ne seront pas reconnus.

### Choisir le port { #portu-sec }

Le **port**, c'est l'endroit par lequel ta carte est reliée à l'ordinateur. L'ordinateur donne un nom à chaque appareil USB.

Ouvre le menu **Outils > Port** (**Tools > Port**) et choisis ta carte :

| Ordinateur | À quoi ressemble le nom du port ? |
| --- | --- |
| :fontawesome-brands-windows: Windows | Comme `COM3` ou `COM5` (le numéro peut changer) |
| :fontawesome-brands-apple: macOS | `/dev/cu.usbserial-…` ou `/dev/cu.wchusbserial…` |
| :fontawesome-brands-linux: Linux | `/dev/ttyUSB0` |

!!! tip "Lequel est ma carte ?"

    S'il y a plusieurs ports dans la liste, débranche le câble et regarde à nouveau le menu. **Le port qui disparaît, c'est ta carte.** Rebranche le câble et choisis ce port.

</div>

??? question "Le menu Port est vide ou grisé"

    Cela veut dire que ton ordinateur ne voit pas la carte. Essaie dans l'ordre :

    1. **Essaie un autre câble.** C'est la cause la plus fréquente.
    2. Branche le câble sur **un autre port USB** de l'ordinateur.
    3. **Installe le pilote.** La puce USB de Pinoo Moto a besoin du pilote CH340 : [Pilote CH340 (WCH)](https://www.wch-ic.com/downloads/CH341SER_ZIP.html){ target="_blank" }. Redémarre l'ordinateur après l'installation.

[:material-arrow-right-circle: Étape suivante : 4. Ton premier code](first-code.md){ .md-button .md-button--primary }

---
icon: material/usb
---

# 5. Brancher la carte

Nous allons maintenant brancher ta carte à l'ordinateur avec le câble et dire à l'Arduino IDE : « nous allons travailler avec cette carte ».

![Schéma de branchement de la carte Pinoo ESP32 à l'ordinateur](assets/baglanti-semasi.svg)
/// caption
Le petit bout du câble va dans la prise micro-USB sous l'ESP32, le grand bout va dans l'ordinateur.
///

<div class="pinoo-steps" markdown>

### Brancher le câble

1. Branche le **petit bout** du câble micro-USB dans la prise juste sous l'ESP32. Un côté de la fiche est plat, l'autre est biseauté. Trouve le sens où elle rentre facilement, sans forcer.
2. Branche le **grand bout** dans un port USB de ton ordinateur.

Une petite lumière s'allume sur la carte. Cela veut dire que la carte reçoit de l'électricité. :zap:

!!! warning "Le bon câble, c'est important"

    Certains câbles ne font que charger et ne transfèrent pas de données. Si la lumière de la carte est allumée mais que l'ordinateur ne voit pas la carte à l'étape suivante, **essaie un autre câble**.

### Choisir ta carte

Dans l'Arduino IDE, va dans **Outils > Carte > Pinoo ESP32 Boards > Pinoo ESP32**.

!!! danger "Ne choisis pas la mauvaise carte"

    La liste contient d'autres cartes ESP32 comme « ESP32 Dev Module ». Ne les choisis pas ; prends toujours **Pinoo ESP32**. Sinon, les noms des ports (DOOR1, DOOR2…) ne seront pas reconnus.

### Choisir le port { #portu-sec }

Le **port**, c'est l'endroit par lequel ta carte est reliée à l'ordinateur. L'ordinateur donne un nom à chaque appareil USB.

Ouvre le menu **Outils > Port** (**Tools > Port**) et choisis ta carte :

| Ordinateur | À quoi ressemble le nom du port ? |
| --- | --- |
| :fontawesome-brands-windows: Windows | Comme `COM3` ou `COM5` (le numéro peut changer) |
| :fontawesome-brands-apple: macOS | `/dev/cu.usbserial-…` ou `/dev/cu.SLAB_USBtoUART` |
| :fontawesome-brands-linux: Linux | `/dev/ttyUSB0` |

!!! tip "Lequel est ma carte ?"

    S'il y a plusieurs ports dans la liste, débranche le câble et regarde à nouveau le menu. **Le port qui disparaît, c'est ta carte.** Rebranche le câble et choisis ce port.

</div>

Tu dois maintenant voir le nom de ta carte et son port en haut de l'Arduino IDE :

![La barre du haut de l'Arduino IDE](assets/ide-dugmeleri.svg)
/// caption
La barre du haut de l'Arduino IDE : (1) Vérifier, (2) Téléverser, (3) Carte et port, (4) Moniteur série
///

??? question "Le menu Port est vide ou grisé"

    Cela veut dire que ton ordinateur ne voit pas la carte. Essaie dans l'ordre :

    1. **Essaie un autre câble.** C'est la cause la plus fréquente.
    2. Branche le câble sur **un autre port USB** de l'ordinateur.
    3. **Installe le pilote.** Selon la puce USB de ta carte, il te faut l'un de ces deux pilotes. Installer les deux ne pose aucun problème :
        * [Pilote CP210x (Silicon Labs)](https://www.silabs.com/developer-tools/usb-to-uart-bridge-vcp-drivers){ target="_blank" }
        * [Pilote CH340 (WCH)](https://www.wch-ic.com/downloads/CH341SER_ZIP.html){ target="_blank" }

        Redémarre l'ordinateur après l'installation.

[:material-arrow-right-circle: Étape suivante : 6. Ton premier code texte](first-code.md){ .md-button .md-button--primary }

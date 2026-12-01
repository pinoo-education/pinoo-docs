---
icon: material/hand-wave
---

# Bienvenue

Bienvenue dans la documentation Pinoo ESP32. Tu y trouveras les guides d'installation, des exemples de modules et des projets IoT pour la carte Pinoo ESP32, ainsi que l'utilisation de la plateforme iot.pinoo.io.

![Carte Pinoo ESP32](assets/pinoo-esp32-v1-2.png){ width="420" loading=lazy }

!!! tip "Tu débutes ?"

    Suis le [Guide de démarrage rapide](quick-start/index.md). Il t'explique pas à pas, avec des images, l'installation, le branchement de la carte et ton premier code. Les étapes ci-dessous sont un court résumé pour ceux qui ont déjà fait l'installation.

<div class="pinoo-steps" markdown>

### Installer l'Arduino IDE

Pour programmer la carte Pinoo ESP32 avec du code texte, tu dois installer le logiciel Arduino IDE sur ton ordinateur.

1. Va sur le [site officiel d'Arduino](https://www.arduino.cc/en/software){ target="_blank" }.
2. Télécharge la dernière version stable pour ton système d'exploitation (Windows, macOS, Linux).
3. Lance le fichier d'installation téléchargé et suis les instructions à l'écran.

* [Préparer l'environnement de développement](basics/setup.md)

### Installer les paquets de cartes ESP32 et Pinoo

Pour que l'Arduino IDE reconnaisse la carte Pinoo ESP32, il faut deux paquets de cartes : le paquet ESP32 d'Espressif et le paquet de cartes Pinoo.

1. Ouvre l'Arduino IDE et va dans **Fichier > Préférences** (**File > Preferences**).
2. Colle ces deux adresses l'une sous l'autre dans la case **URL de gestionnaire de cartes supplémentaires** (**Additional Boards Manager URLs**), puis clique sur **OK** :

    ```text
    https://espressif.github.io/arduino-esp32/package_esp32_index.json
    https://raw.githubusercontent.com/mobilitysoftware/pinoo_boards_arduino/main/package_pinoo_index.json
    ```

3. Ouvre **Outils > Carte > Gestionnaire de carte...** (**Tools > Board > Boards Manager...**).
4. Tape `esp32` dans la barre de recherche et installe **esp32 by Espressif Systems**.
5. Tape `Pinoo` dans la barre de recherche et installe **Pinoo ESP32 Boards**.

* [4. Installer l'Arduino IDE (pas à pas, avec images)](quick-start/install.md)

### Installer le pilote USB

Pour que ton ordinateur reconnaisse la carte et puisse y téléverser du code, le pilote USB du module ESP32 (CP210x ou CH340) doit être installé.

1. Branche ta carte à l'ordinateur avec un câble micro-USB.
2. Si l'ordinateur ne reconnaît pas la carte tout seul, télécharge et installe le pilote [CP210x](https://www.silabs.com/developer-tools/usb-to-uart-bridge-vcp-drivers){ target="_blank" } ou [CH340](https://www.wch-ic.com/downloads/CH341SER_ZIP.html){ target="_blank" }.
3. Une fois l'installation terminée, tu dois voir le port de ta carte (par exemple `COM3` ou `/dev/ttyUSB0`) dans le menu **Outils > Port** de l'Arduino IDE.

* [5. Brancher la carte](quick-start/connect.md)

### Téléverser le code de test

Pour vérifier que tout fonctionne, téléversons un code de test simple qui fait fonctionner les composants intégrés de la carte.

1. Choisis la carte **Outils > Carte > Pinoo ESP32 Boards > Pinoo ESP32**.
2. Dans **Outils > Port**, choisis le port de ta carte.
3. Ouvre l'exemple **Fichier > Exemples > Pinoo Modules > Pinoo\_ESP32 > Internal\_Components** et clique sur **Téléverser**.

!!! warning "Attention"

    Avant de téléverser, vérifie que **Outils > Carte > Pinoo ESP32 Boards > Pinoo ESP32** est bien sélectionnée. Si tu choisis une autre carte comme « ESP32 Dev Module », le code ne compilera pas et tu auras l'erreur `Pinoo.h: No such file or directory`, car la bibliothèque Pinoo n'est visible que lorsqu'une carte Pinoo est sélectionnée.

* [Comment téléverser du code ?](basics/upload-code.md)

### Découvrir ce que tu peux faire

Bravo ! Tu as terminé l'installation et téléversé ton premier code sur la Pinoo ESP32. Il est temps de découvrir ce que cette carte sait faire.

* **Wi-Fi et Bluetooth :** l'ESP32 au cœur de la carte peut se connecter à Internet et parler à ton téléphone en Bluetooth. Grâce à iot.pinoo.io, tu peux suivre et contrôler tes projets depuis n'importe où dans le monde.
* **10 ports de couleur :** branche les modules Pinoo sur les ports RJ11 et fais-les fonctionner en quelques secondes, sans soudure ni câblage compliqué. Les couleurs des ports indiquent quel module va où.
* **Pilote de moteurs :** grâce au pilote de moteurs de la carte, tu peux piloter directement deux moteurs DC ou un moteur pas à pas.
* **Composants intégrés :** deux lumières RVB et un récepteur infrarouge (IR) sont déjà sur la carte. Pas besoin de module en plus pour les projets avec télécommande.

Passe à l'étape suivante pour explorer le plan des ports de la carte, l'utilisation des modules et des projets IoT prêts à l'emploi.

* [Qu'est-ce que la carte Pinoo ESP32 ?](basics/what-is-pinoo-esp32.md)
* [Plan de la carte Pinoo ESP32](basics/board-map.md)
* [Utiliser les modules](modules/led.md)
* [Connexion Wi-Fi (provisioning)](iot-projects/wifi-provisioning.md)
* [Projets IoT](iot-projects/button-iot.md)
* [Documentation IoT Pinoo (iot.pinoo.io)](../iot/index.md)

</div>

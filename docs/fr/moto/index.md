---
icon: material/hand-wave
---

# Bienvenue

Bienvenue dans Pinoo Moto Docs. Ici, tu trouveras des projets, des informations et des guides d'utilisation préparés pour la carte Pinoo Moto.

<div class="pinoo-steps" markdown>

### Installer l'Arduino IDE

Pour programmer la carte Pinoo Moto avec du code texte, tu dois installer le logiciel Arduino IDE sur ton ordinateur.

1. Va sur le [site officiel d'Arduino](https://www.arduino.cc/en/software).
2. Télécharge la dernière version stable qui correspond à ton système d'exploitation (Windows, macOS, Linux).
3. Lance le fichier d'installation que tu as téléchargé, suis les instructions à l'écran et termine l'installation.

* [Qu'est-ce que l'Arduino IDE ? Comment l'utiliser ?](basics/arduino-ide.md)

### Installer la bibliothèque Pinoo Boards

Pour que l'Arduino IDE reconnaisse la famille de cartes Pinoo, nous devons ajouter le paquet de cartes (board manager).

1. Ouvre l'Arduino IDE. Va dans le menu **Fichier > Préférences** (**File > Preferences**).
2. Dans **URL de gestionnaire de cartes supplémentaires** (**Additional Boards Manager URLs**), colle l'adresse URL du paquet de cartes Pinoo et clique sur « OK ».
3. Va dans **Outils > Carte > Gestionnaire de carte...** (**Tools > Board > Boards Manager...**).
4. Tape `Pinoo` dans la barre de recherche et installe le paquet de cartes qui apparaît avec le bouton **Installer** (**Install**).

* [Qu'est-ce que la bibliothèque Pinoo Boards ? Comment l'installer et l'utiliser ?](basics/pinoo-boards-library.md)

### Installer le pilote de la Pinoo Moto

Pour que ton ordinateur reconnaisse ta carte Pinoo Moto et puisse y téléverser du code, le pilote de communication USB (CH340 ou CP2102) doit être installé.

1. Branche ta carte à ton ordinateur avec le câble USB.
2. Si ton ordinateur ne reconnaît pas la carte tout seul, télécharge et installe le pilote CH340 ou CP2102 récent qui correspond à ton système d'exploitation.
3. Une fois l'installation terminée, tu dois voir le port COM de ta carte dans le menu **Outils > Port** (**Tools > Port**) de l'Arduino IDE (par exemple COM3 ou `/dev/ttyUSB0`).

### Téléverser le code de test sur la carte

Pour vérifier que tout fonctionne bien, téléversons un code de test simple qui fait marcher les composants intégrés de la carte.

1. Ouvre l'Arduino IDE et choisis la carte Pinoo Moto dans le menu **Outils > Carte**.
2. Vérifie que tu as bien choisi le port de ta carte dans **Outils > Port**.
3. Choisis l'exemple **Fichier > Exemples > Pinoo Modules > Pinoo\_Moto > Internal\_Components** (**File > Examples**), puis appuie sur le bouton **Téléverser** (**Upload**).

!!! warning "Attention"

    Avant de téléverser le code, vérifie que **Outils > Carte > Pinoo AVR Boards > Pinoo Moto** est bien sélectionné. Si tu choisis « Arduino Uno », le code ne se compile pas et tu obtiens l'erreur `Pinoo.h: No such file or directory`, car la bibliothèque Pinoo n'apparaît que quand une carte Pinoo est sélectionnée. Dans ce cas, change la carte pour **Pinoo Moto**.

### Découvrir ce que tu peux faire

Bravo ! Tu as terminé l'installation et téléversé ton premier code sur la Pinoo Moto. C'est le moment de découvrir tout ce que cette carte puissante sait faire.

* Beaucoup de moteurs : avec les 4 puissants pilotes de moteur de ta carte, tu peux contrôler en même temps des moteurs à courant continu, des servomoteurs ou des moteurs pas à pas, et réaliser des projets de robotique avancés.
* La facilité du RJ11 : sans soudure ni branchements compliqués, tu branches les modules capteurs Pinoo sur les ports RJ11 et ils fonctionnent en quelques secondes.
* Contrôle sans fil : avec les emplacements Bluetooth/Wi-Fi intégrés et externes, tu peux contrôler tes projets à distance depuis des applications mobiles et par Internet.

Passe à l'étape suivante pour découvrir des modèles de projets prêts à l'emploi et l'utilisation détaillée des fonctions des bibliothèques de capteurs et de moteurs !

* [Plan de la carte Pinoo Moto](basics/board-map.md)
* [Plan des canaux moteur](motors/channel-map.md)
* [Utiliser les composants intégrés](onboard/buzzer.md)
* [Utiliser les modules](modules/led.md)
* [Qu'est-ce que l'IoT ?](iot/what-is-iot.md)
* [Qu'est-ce que iot.pinoo.io ?](iot/what-is-iot-pinoo-io.md)
* [Comment utiliser la Pinoo Moto avec iot.pinoo.io ?](iot/use-with-iot-pinoo-io.md)
* [Dépannage](troubleshooting.md)

</div>

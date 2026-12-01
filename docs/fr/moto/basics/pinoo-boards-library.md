---
icon: material/package-variant
---

# Qu'est-ce que la bibliothèque Pinoo Boards ? Comment l'installer et l'utiliser ?

La bibliothèque **Pinoo Boards** est le paquet de cartes officiel qui permet à l'Arduino IDE de reconnaître nos cartes Pinoo Shield, Pinoo ONE, Pinoo Bricky ou Pinoo Moto, de faire correspondre automatiquement leurs plans de broches et d'installer les fichiers de carte nécessaires.

Une fois ce paquet installé dans l'Arduino IDE, tu peux choisir facilement tes cartes Pinoo dans le gestionnaire de carte de l'Arduino IDE et commencer à programmer tes projets en texte.

***

### Étapes d'installation

<div class="pinoo-steps" markdown>

### Télécharge et installe l'Arduino IDE

Va sur la page de téléchargement officielle d'Arduino et télécharge la dernière version stable. Pour une installation rapide, si tu utilises Windows, choisis « Windows Win 10 and newer, 64 bits » ; si tu utilises macOS, télécharge la version Apple Silicon ou Intel qui correspond à ton ordinateur : [Page officielle de téléchargement d'Arduino Software](https://www.arduino.cc/en/software)

Lance le fichier d'installation téléchargé, accepte les contrats de licence et suis les étapes. Si des messages d'installation de pilote (driver) apparaissent, accepte-les bien.

!!! warning "Attention"

    **Pilotes CH340 (Drivers) :** pour communiquer avec l'ordinateur, les cartes Pinoo utilisent en général des puces de conversion USB-série CH340. Si ton système d'exploitation n'installe pas le pilote CH340 tout seul, le port COM peut ne pas apparaître quand tu branches ta carte à l'ordinateur. Dans ce cas, tu devras peut-être installer le pilote CH340 toi-même. Pour télécharger le pilote CH340, [clique ici](https://www.wch-ic.com/downloads/ch341ser_zip.html).

### Ajoute les URL du gestionnaire de cartes Pinoo

Lance l'Arduino IDE. Au premier démarrage, attends que les bibliothèques nécessaires et les paquets de cartes de base se téléchargent automatiquement. Ensuite :

1. Ouvre le menu **Fichier (File)** -> **Préférences (Preferences)**.
2. Va dans la partie **URL de gestionnaire de cartes supplémentaires (Additional Boards Manager URLs)**.
3. Colle les trois adresses URL ci-dessous dans la case (chacune sur une nouvelle ligne) :

```url
https://arduino.esp8266.com/stable/package_esp8266com_index.json
https://espressif.github.io/arduino-esp32/package_esp32_index.json
https://raw.githubusercontent.com/mobilitysoftware/pinoo_boards_arduino/main/package_pinoo_index.json
```

4. Clique sur le bouton **OK** pour fermer la fenêtre.

!!! info "Info"

    Pour ajouter plusieurs URL, clique sur la petite icône de fenêtre tout à droite de la case (la zone de modification du texte) : tu peux y ajouter chaque URL sur une nouvelle ligne, l'une sous l'autre.

### Installe les paquets de cartes Pinoo

Après avoir ajouté l'adresse du paquet, nous devons télécharger les définitions des cartes :

1. Clique sur le menu **Outils (Tools)** -> **Carte (Board)** -> **Gestionnaire de carte... (Boards Manager...)** (ou clique sur l'icône de carte électronique dans la barre de gauche).
2. Tape **Pinoo** dans la zone de recherche.
3. Trouve le paquet **Pinoo AVR Boards** et clique sur le bouton **Installer (Install)**. La Pinoo Moto n'a besoin que de ce paquet.

!!! info "Info"

    Si tu utilises aussi d'autres cartes Pinoo, tu peux installer les paquets **Pinoo ESP32 Boards** (pour la Pinoo ESP32) et **Pinoo ESP8266 Boards** (pour le module ESP-01 branché sur la Pinoo Moto). Pour la connexion IoT, regarde la page [Comment utiliser la Pinoo Moto avec iot.pinoo.io ?](../iot/use-with-iot-pinoo-io.md).

### Choisis ta carte et ton port

Quand l'installation est terminée, branche ta carte à l'ordinateur avec le câble USB et suis ces étapes dans l'Arduino IDE :

1. Dans **Outils (Tools)** -> **Carte (Board)** -> **Pinoo**, choisis la carte que tu utilises (par ex. _Pinoo Moto_, _Pinoo ONE_, _Pinoo ESP32_, etc.).
2. Dans le menu **Outils (Tools)** -> **Port**, choisis le port COM de ta carte (par ex. _COM3_, _COM4_ ou, sur macOS, _wchusbserial..._).

Quand c'est fait, tu es prêt à téléverser du code !

!!! warning "Attention"

    Pour la Pinoo Moto, il faut absolument choisir la carte **Pinoo Moto**. Si tu choisis une carte générale « Arduino Uno », le code ne se compile pas (`Pinoo.h: No such file or directory`). Si tu choisis **Pinoo ONE**, le code se compile, mais le SDK croit que la carte est une Pinoo ONE et les canaux moteur ne fonctionnent pas.

</div>

***

### Guide de dépannage de l'installation et du pilote

Si ta carte n'apparaît pas dans la liste des ports quand tu la branches à l'ordinateur avec le câble USB, ou si le paquet n'apparaît pas dans le gestionnaire de carte, vérifie les points suivants :

1. **Vérifie le câble :** assure-toi que ton câble n'est pas seulement un câble de charge, mais un **câble de transfert de données (câble data)**.
2. **Gestionnaire de périphériques :** ouvre le Gestionnaire de périphériques de ton ordinateur et regarde si ta carte est reconnue dans **Ports (COM et LPT)**. S'il y a un point d'exclamation jaune ou si l'appareil n'apparaît pas, installe le pilote CH340 toi-même. [Page de téléchargement du pilote CH340](https://www.wch-ic.com/downloads/ch341ser_zip.html)
3. **Connexion Internet :** si le paquet n'apparaît pas quand tu cherches « Pinoo » dans le gestionnaire de carte, vérifie que tu as copié l'URL du gestionnaire de cartes supplémentaires en entier et que ta connexion Internet fonctionne.

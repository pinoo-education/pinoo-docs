---
icon: material/download
---

# 4. Installer l'Arduino IDE

!!! abstract "Le niveau suivant : le code texte"

    Tu as appris à programmer avec des blocs. Maintenant, nous allons faire la même chose **en écrivant du code**. Le texte que tu as vu dans l'onglet **C++** de l'éditeur de blocs, c'est exactement ça. Le code texte paraît un peu plus difficile au début, mais il te permet de faire tout ce que les blocs ne font pas.

    Si tu préfères continuer avec les blocs, tu peux passer cette partie.

Pour envoyer à ta carte du code que tu écris, nous allons installer deux choses sur ton ordinateur :

1. **Arduino IDE** : le programme dans lequel tu écriras ton code. Imagine un cahier, mais pour la carte.
2. **Le paquet Pinoo ESP32** : un complément qui fait connaître la carte Pinoo ESP32 à l'Arduino IDE.

Tu ne fais ces étapes **qu'une seule fois**. La prochaine fois, tu pourras directement écrire du code.

<div class="pinoo-steps" markdown>

### Télécharger l'Arduino IDE

Va sur [arduino.cc/en/software](https://www.arduino.cc/en/software){ target="_blank" }. Choisis la version qui correspond à ton ordinateur :

=== ":fontawesome-brands-windows: Windows"

    Clique sur le lien **Windows Win 10 and newer, 64 bits**.

=== ":fontawesome-brands-apple: macOS"

    Si ton Mac est récent (M1, M2, M3…), choisis **Apple Silicon** ; s'il est plus ancien, choisis **Intel**. Si tu n'es pas sûr, regarde **À propos de ce Mac** dans le menu :fontawesome-brands-apple: en haut à gauche.

=== ":fontawesome-brands-linux: Linux"

    Télécharge la version **Linux AppImage 64 bits**.

La page peut te demander un don. Pour télécharger sans faire de don, appuie sur le bouton **Just Download**.

### Installer l'Arduino IDE

Double-clique sur le fichier téléchargé pour l'ouvrir. Pendant l'installation :

* Avance en cliquant sur **I Agree** (j'accepte) et **Next** (suivant).
* Si une question du type « Voulez-vous installer ce logiciel de périphérique ? » apparaît, choisis **Installer**. Ces pilotes permettent à ta carte de parler avec l'ordinateur.

Une fois l'installation terminée, ouvre l'Arduino IDE. À la première ouverture, il peut télécharger quelques éléments pendant quelques minutes ; patiente.

!!! tip "Tu veux les menus en français ?"

    Dans la fenêtre **File > Preferences**, choisis **Français** dans la case **Language** et appuie sur **OK**. Dans ce guide, nous écrivons les noms des menus en français et en anglais.

### Ajouter l'adresse de Pinoo

Nous allons indiquer à l'Arduino IDE où trouver les paquets Pinoo.

1. Ouvre le menu **Fichier > Préférences** (**File > Preferences**).
2. Clique sur la petite icône de fenêtre :material-application-edit-outline: à droite de la case **URL de gestionnaire de cartes supplémentaires** (**Additional boards manager URLs**).
3. Copie et colle ces **deux lignes** dans la case qui s'ouvre (tu peux les copier avec le bouton :material-content-copy: en haut à droite) :

    ```text
    https://espressif.github.io/arduino-esp32/package_esp32_index.json
    https://raw.githubusercontent.com/mobilitysoftware/pinoo_boards_arduino/main/package_pinoo_index.json
    ```

4. Appuie deux fois sur **OK**.

!!! info "À quoi servent ces adresses ?"

    La première est l'adresse des fichiers de base de l'ESP32, la deuxième celle des cartes Pinoo. C'est un peu comme ajouter une boutique d'applications à ton téléphone.

### Installer le paquet ESP32

1. Clique sur l'icône **Gestionnaire de carte** :material-developer-board: dans le menu de gauche. (Ou **Outils > Carte > Gestionnaire de carte**.)
2. Tape **esp32** dans la case de recherche.
3. Trouve **esp32 by Espressif Systems** et appuie sur **INSTALLER** (**INSTALL**).

!!! warning "Cela peut prendre du temps"

    Ce paquet est gros (quelques centaines de Mo). Selon ta connexion, cela peut prendre 5 à 10 minutes. Ne ferme pas le programme pendant que la barre du bas se remplit.

### Installer le paquet Pinoo ESP32

1. Dans la même case de recherche, tape cette fois **Pinoo**.
2. Trouve **Pinoo ESP32 Boards** et appuie sur **INSTALLER**.

Quand tu vois **INSTALLÉ** (**INSTALLED**) à côté du paquet, cette étape est terminée ! :tada:

</div>

!!! success "Vérifie"

    Ouvre le menu **Outils > Carte** (**Tools > Board**). Si tu vois **Pinoo ESP32 Boards** dans la liste, tout va bien.

??? question "Pinoo ESP32 Boards n'apparaît pas dans la liste"

    * Il reste peut-être une espace au début ou à la fin des adresses collées. Rouvre la fenêtre **Préférences** et vérifie.
    * Ferme l'Arduino IDE et rouvre-le, puis cherche à nouveau **Pinoo** dans le Gestionnaire de carte.
    * Vérifie ta connexion Internet.

[:material-arrow-right-circle: Étape suivante : 5. Brancher la carte](connect.md){ .md-button .md-button--primary }

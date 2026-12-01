---
icon: material/rocket-launch
---

# Démarrage rapide avec Pinoo Pi

Salut ! :wave: Dans ce guide, tu vas sortir la Pinoo Pi de sa boîte, la brancher sur un Raspberry Pi, installer **Pinoo OS** et faire fonctionner **ton premier code**, à la fois avec des blocs (Pinoo Studio) et en l'écrivant (Arduino IDE). Nous ferons chaque étape ensemble, tranquillement.

!!! info "Comment fonctionne la Pinoo Pi ?"
    La Pinoo Pi est une carte qui se branche sur un **Raspberry Pi**. Le Raspberry Pi est un petit ordinateur : tu y branches un écran, un clavier et une souris, et tu l'utilises comme un ordinateur normal. Pinoo Studio et l'Arduino IDE sont déjà prêts dans cet ordinateur, sur **Pinoo OS**. Tu n'as donc pas besoin d'un autre ordinateur.

## De quoi as-tu besoin ?

<div class="grid cards" markdown>

-   :material-developer-board:{ .lg } **Carte Pinoo Pi**

    La carte avec 8 ports de couleur.

-   :material-raspberry-pi:{ .lg } **Raspberry Pi 5**

    Le petit ordinateur qui se branche sous la Pinoo Pi.

-   :material-sd:{ .lg } **Carte microSD et lecteur de carte**

    Au moins **16 Go**. Pinoo OS sera installé dessus.

-   :material-monitor:{ .lg } **Écran, clavier et souris**

    Pour utiliser le Raspberry Pi comme un ordinateur.

-   :material-power-plug:{ .lg } **Adaptateur secteur**

    Un adaptateur **9V–12V DC** pour la Pinoo Pi.

-   :material-laptop:{ .lg } **Un autre ordinateur** *(seulement pour l'étape 2)*

    Pour écrire Pinoo OS sur la carte microSD.

</div>

## Feuille de route

| Étape | Que vas-tu faire ? | Durée |
| --- | --- | --- |
| [1. Découvre ta carte](meet-the-board.md) | Tu vas découvrir les éléments de la carte et ses ports de couleur. | 5 min |
| [2. Installer Pinoo OS](install-os.md) | Tu vas écrire Pinoo OS sur la carte microSD. | 20 min |
| [3. Brancher et allumer](first-start.md) | Tu vas brancher la Pinoo Pi sur le Raspberry Pi et l'allumer pour la première fois. | 10 min |
| [4. Premier code avec Pinoo Studio](first-code-studio.md) | Avec des blocs, tu vas faire une LED qui s'allume quand tu appuies sur un bouton. | 15 min |
| [5. Premier code avec l'Arduino IDE](first-code-arduino.md) | Tu vas faire la même chose en écrivant du code. | 15 min |

## Petit lexique

| Mot | Que veut-il dire ? |
| --- | --- |
| **Pinoo OS** | Le système d'exploitation qui tourne sur le Raspberry Pi, avec les outils Pinoo déjà prêts. |
| **HAT** | Une carte en plus qui se branche sur le Raspberry Pi. La Pinoo Pi est un HAT. |
| **Code** | Un texte ou des blocs qui disent à la carte ce qu'elle doit faire. |
| **Module** | Une petite pièce qu'on branche sur la carte : une LED, un bouton, un capteur, etc. |
| **Port** | Les prises de couleur numérotées sur les bords de la carte. Les modules s'y branchent avec un câble. |

[:material-arrow-right-circle: C'est parti : 1. Découvre ta carte](meet-the-board.md){ .md-button .md-button--primary }

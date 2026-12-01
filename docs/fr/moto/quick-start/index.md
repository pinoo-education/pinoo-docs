---
icon: material/rocket-launch
---

# Démarrage rapide avec Pinoo Moto

Salut ! :wave: Dans ce guide, tu vas sortir la carte Pinoo Moto de sa boîte, **faire fonctionner ton premier code**, brancher un module et **faire tourner ton premier moteur**. Tu n'as besoin de rien savoir à l'avance. Nous ferons chaque étape ensemble, tranquillement.

!!! info "Pinoo Studio et Pinoo Moto"
    Pinoo Moto n'est pas encore disponible dans Pinoo Studio (le codage avec des blocs). C'est pour ça que, dans ce guide, nous allons écrire et téléverser le code avec l'**Arduino IDE**. Quand Pinoo Moto sera ajoutée à Pinoo Studio, les étapes pour coder avec des blocs arriveront aussi dans ce guide.

!!! tip "Combien de temps ça prend ?"

    En tout, environ **45 à 60 minutes**. Le plus long, c'est le téléchargement des programmes sur l'ordinateur. Tu peux boire un verre d'eau pendant ce temps :blush:

## De quoi as-tu besoin ?

<div class="grid cards" markdown>

-   :material-developer-board:{ .lg } **Carte Pinoo Moto**

    La carte qui sort de la boîte. Sur son bord du haut, il y a quatre pilotes de moteur et des prises blanches.

-   :material-usb:{ .lg } **Câble USB-C**

    Il doit pouvoir **transférer des données** (les câbles qui ne font que charger ne marchent pas).

-   :material-laptop:{ .lg } **Ordinateur**

    Windows, macOS ou Linux. Il doit être connecté à Internet.

-   :material-lightbulb-on-outline:{ .lg } **Modules LED et bouton** *(pour l'étape 5)*

    Les petits modules et leurs câbles du kit Pinoo.

-   :material-engine:{ .lg } **Moteur DC et boîtier de piles** *(pour l'étape 6)*

    Pour faire tourner le moteur, il faut une alimentation externe (par exemple 4 piles AA). L'USB ne suffit pas pour les moteurs.

</div>

## Feuille de route

| Étape | Que vas-tu faire ? | Durée |
| --- | --- | --- |
| [1. Découvre ta carte](meet-the-board.md) | Tu vas découvrir les éléments de la carte et ses ports de couleur. | 5 min |
| [2. Installer l'Arduino IDE](install.md) | Tu vas installer le programme pour écrire du code et le paquet Pinoo. | 15 min |
| [3. Brancher la carte](connect.md) | Tu vas choisir ta carte et son port dans l'Arduino IDE. | 5 min |
| [4. Ton premier code](first-code.md) | Tu vas allumer les lumières de la carte de toutes les couleurs et faire sonner le buzzer. | 10 min |
| [5. Ton premier module](first-module.md) | Tu vas contrôler une LED avec un bouton. | 10 min |
| [6. Ton premier moteur](first-motor.md) | Tu vas faire tourner un moteur DC en avant et en arrière. | 10 min |

## Petit lexique

| Mot | Que veut-il dire ? |
| --- | --- |
| **Code** | Un texte qui dit à la carte ce qu'elle doit faire. C'est comme une recette : il explique quoi faire, étape par étape. |
| **Téléverser** | Envoyer le code que tu as préparé vers la carte, par le câble. |
| **Module** | Une petite pièce qu'on branche sur la carte : une LED, un bouton, un capteur, etc. |
| **Port** | Les prises de couleur numérotées sur le bord du bas de la carte. Les modules s'y branchent avec un câble. |
| **Pilote de moteur** | La pièce qui alimente les moteurs et les fait tourner grâce au code. Pinoo Moto en a quatre. |

[:material-arrow-right-circle: C'est parti : 1. Découvre ta carte](meet-the-board.md){ .md-button .md-button--primary }

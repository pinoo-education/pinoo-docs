---
icon: material/rocket-launch
---

# Démarrage rapide avec Pinoo ESP32

Salut ! :wave: Dans ce guide, tu vas sortir la carte Pinoo ESP32 de sa boîte et **faire fonctionner ton premier code**. Tu n'as besoin de rien savoir à l'avance. Nous ferons chaque étape ensemble, tranquillement.

D'abord, nous allons coder **avec des blocs** : tu vas glisser-déposer des blocs comme des pièces de puzzle pour allumer les lumières de ta carte, puis contrôler une LED avec un bouton. Quand tu seras à l'aise avec les blocs, tu pourras passer au **code texte** (Arduino IDE).

!!! tip "Combien de temps ça prend ?"

    Les deux premières étapes avec les blocs prennent environ **20 à 30 minutes**. La partie Arduino IDE prend encore 30 à 45 minutes ; le plus long, c'est le téléchargement des programmes. Tu peux boire un verre d'eau pendant ce temps :blush:

## De quoi as-tu besoin ?

<div class="grid cards" markdown>

-   :material-developer-board:{ .lg } **Carte Pinoo ESP32**

    La carte qui sort de la boîte. Elle a un carré doré (l'ESP32) au milieu.

-   :material-usb:{ .lg } **Câble micro-USB**

    Il ressemble à un câble de chargeur de téléphone. Il doit pouvoir **transférer des données** (les câbles qui ne font que charger ne marchent pas).

-   :material-laptop:{ .lg } **Ordinateur**

    Windows, macOS ou Linux. Il doit être connecté à Internet.

-   :material-lightbulb-on-outline:{ .lg } **Modules LED et bouton** *(pour les étapes 3 et 7)*

    Les petits modules et leurs câbles du kit Pinoo.

</div>

## Feuille de route

À la fin de chaque étape, un lien t'emmène à la suivante. Les trois premières étapes se font **avec des blocs**, les quatre suivantes sont pour le **code texte**.

```mermaid
flowchart LR
  A["1. Découvre ta carte"] --> B["2. Premier code avec des blocs"]
  B --> C["3. Un module avec des blocs"]
  C -. "le niveau suivant" .-> D["4-7. Code texte<br/>avec l'Arduino IDE"]
```

**Coder avec des blocs** (pinoocode.com ou Pinoo Studio)

| Étape | Que vas-tu faire ? | Durée |
| --- | --- | --- |
| [1. Découvre ta carte](meet-the-board.md) | Tu vas découvrir les éléments de la carte et ses ports de couleur. | 5 min |
| [2. Premier code avec des blocs](blocks.md) | Tu vas glisser-déposer des blocs pour faire clignoter les lumières de la carte comme une voiture de police. | 10 min |
| [3. Premier module avec des blocs](blocks-module.md) | Tu vas brancher une LED et un bouton, et allumer la LED en appuyant sur le bouton. | 10 min |

**Le niveau suivant : le code texte** (Arduino IDE)

| Étape | Que vas-tu faire ? | Durée |
| --- | --- | --- |
| [4. Installer l'Arduino IDE](install.md) | Tu vas installer le programme pour écrire du code (Arduino IDE) et le paquet Pinoo. | 15 min |
| [5. Brancher la carte](connect.md) | Tu vas choisir ta carte et son port dans l'Arduino IDE. | 5 min |
| [6. Ton premier code texte](first-code.md) | Tu vas écrire et téléverser un code qui allume les lumières de la carte de toutes les couleurs. | 10 min |
| [7. Un module en code texte](first-module.md) | Tu vas contrôler la LED et le bouton en écrivant du code. | 10 min |

## Petit lexique

Tu verras souvent ces mots dans le guide. Pas d'inquiétude, ils sont tous simples :

| Mot | Que veut-il dire ? |
| --- | --- |
| **Code** | Un texte qui dit à la carte ce qu'elle doit faire. C'est comme une recette : il explique quoi faire, étape par étape. |
| **Bloc** | Une pièce de puzzle avec une commande écrite dessus. Tu fais du code en empilant des blocs. |
| **Téléverser** | Envoyer le code que tu as préparé vers la carte, par le câble. |
| **Module** | Une petite pièce qu'on branche sur la carte : une LED, un bouton, un capteur, etc. |
| **Port** | Les prises de couleur numérotées sur les bords de la carte. Les modules s'y branchent avec un câble. |
| **LED** | Une petite lumière qui s'allume quand elle reçoit de l'électricité. |

[:material-arrow-right-circle: C'est parti : 1. Découvre ta carte](meet-the-board.md){ .md-button .md-button--primary }

---
icon: material/code-braces
---

# 6. Ton premier code texte

Comme tu l'as fait avec les blocs, nous allons allumer les deux lumières de couleur de ta carte. Mais cette fois, en **écrivant** le code : les lumières vont s'allumer en **rouge, vert, bleu**, l'une après l'autre.

## Comment fonctionne un code ?

Chaque code Arduino a deux parties. Tu peux les comparer au déroulement d'une journée :

```mermaid
flowchart LR
  A(["La carte s'allume"]) --> B["setup()<br/>S'exécute une fois<br/><i>Comme se préparer le matin</i>"]
  B --> C["loop()<br/>Se répète sans fin<br/><i>Comme ce que tu fais chaque jour</i>"]
  C --> C
```

* **`setup()`** : s'exécute **une seule fois** quand la carte s'allume. On s'y prépare : « préparer les lumières », par exemple.
* **`loop()`** : s'exécute ensuite **encore et encore, sans s'arrêter**. Le vrai travail se fait ici : « allumer en rouge, attendre, allumer en vert, attendre… »

## Écrire le code

Ouvre un nouveau croquis dans l'Arduino IDE : **Fichier > Nouveau croquis** (**File > New Sketch**). Efface tout ce qu'il contient et colle le code ci-dessous. Tu peux le copier avec le bouton :material-content-copy: en haut à droite de la boîte de code.

```cpp title="Couleurs.ino"
#include <Pinoo.h>   // Charger la bibliothèque Pinoo

// Les 2 lumières de couleur de la carte (LED RVB)
Pinoo_RgbLed lumieres(PINOO_INTERNAL_RGB, 2);

void setup() {
  lumieres.begin();            // Préparer les lumières
  lumieres.setBrightness(40);  // Luminosité : de 0 (éteint) à 255 (très lumineux)
}

void loop() {
  lumieres.setColorAll(255, 0, 0);  // Allumer en rouge
  delay(1000);                      // Attendre 1 seconde (1000 millisecondes)

  lumieres.setColorAll(0, 255, 0);  // Allumer en vert
  delay(1000);

  lumieres.setColorAll(0, 0, 255);  // Allumer en bleu
  delay(1000);
}
```

!!! info "C'est quoi, le texte qui commence par // ?"

    Ce sont des **commentaires**. La carte ne les lit pas ; ils sont écrits seulement pour nous, les humains. Ils t'aident à te rappeler ce que fait le code.

!!! info "Que veulent dire les trois nombres ?"

    Les trois nombres dans `setColorAll(255, 0, 0)` indiquent, dans l'ordre, la force de la lumière **rouge, verte et bleue**. Chacun va de 0 à 255. Tu mélanges les lumières comme tu mélangerais des peintures !

## Téléverser le code sur la carte

<div class="pinoo-steps" markdown>

### Enregistrer

Enregistre ton code avec **Fichier > Enregistrer** (**File > Save**). Tu peux l'appeler **Couleurs**.

### Vérifier :material-check:

Appuie sur le bouton **✓ Vérifier** (**Verify**) dans la barre du haut. L'Arduino IDE regarde s'il y a des fautes de frappe dans ton code.

Si tu vois un texte de ce genre dans la fenêtre de sortie en bas, tout va bien :

```text
Sketch uses 280416 bytes (21%) of program storage space.
```

La première fois, cette étape peut prendre **1 à 2 minutes**. Les fois suivantes, c'est beaucoup plus rapide.

### Téléverser :material-arrow-right:

Appuie sur le bouton **→ Téléverser** (**Upload**). Le code passe par le câble jusqu'à ta carte. En bas, les pourcentages vont augmenter :

```text
Writing at 0x00010000... (14 %)
...
Hard resetting via RTS pin...
```

Si tu vois **Hard resetting**, le téléversement est terminé ! :tada:

</div>

## Que doit-il se passer ?

Les deux lumières en haut de ta carte doivent s'allumer en **rouge → vert → bleu** et recommencer sans fin. :red_circle: :green_circle: :blue_circle:

Bravo, tu as écrit ton premier code et tu l'as téléversé sur la carte ! :partying_face:

## Apprendre en expérimentant

Modifie un peu le code et téléverse-le de nouveau. Regarde ce qui se passe !

??? example "Expérience 1 : d'autres couleurs"

    En changeant les trois nombres, tu obtiens de nouvelles couleurs :

    | Couleur | Nombres |
    | --- | --- |
    | :yellow_circle: Jaune | `255, 255, 0` |
    | :orange_circle: Orange | `255, 100, 0` |
    | :purple_circle: Violet | `150, 0, 255` |
    | :white_circle: Blanc | `255, 255, 255` |
    | :black_circle: Éteint | `0, 0, 0` |

    Par exemple, `lumieres.setColorAll(255, 255, 0);` allume les lumières en jaune.

??? example "Expérience 2 : plus vite ou plus lentement"

    Change le nombre dans `delay(1000)`. `delay(200)` fait changer les lumières très vite, `delay(3000)` garde chaque couleur 3 secondes.

??? example "Expérience 3 : une couleur différente pour chaque lumière"

    `setColorAll` colore les deux lumières à la fois. Pour les colorer une par une, utilise `setColor`. La première lumière porte le numéro **0**, la deuxième le numéro **1** :

    ```cpp
    lumieres.setColor(0, 255, 0, 0);  // lumière 1 en rouge
    lumieres.setColor(1, 0, 0, 255);  // lumière 2 en bleu
    delay(500);
    lumieres.setColor(0, 0, 0, 255);  // on échange
    lumieres.setColor(1, 255, 0, 0);
    delay(500);
    ```

    Mets ces deux groupes de lignes dans `loop()` et les lumières clignoteront comme une voiture de police ! :police_car:

## Un problème ?

??? question "Le message « Failed to connect » ou « Connecting........ » ne s'arrête pas"

    La carte n'a pas pu passer en mode de réception du code. Essaie ceci :

    1. Appuie sur le bouton **Téléverser**.
    2. Dès que **Connecting…** apparaît en bas, maintiens enfoncé le bouton **BOOT** de la carte.
    3. Relâche le bouton quand les pourcentages commencent à augmenter.

??? question "Erreur « Pinoo.h: No such file or directory »"

    La carte **Pinoo ESP32** n'est pas sélectionnée, ou le paquet Pinoo n'est pas installé. Reviens à [l'étape 4](install.md) et au [choix de la carte à l'étape 5](connect.md).

??? question "Port introuvable (« No such file » ou « port busy »)"

    Le câble s'est peut-être débranché ou le port a changé. Choisis à nouveau le port dans **Outils > Port**. Si le Moniteur série est ouvert dans une autre fenêtre, ferme-le.

??? question "Le téléversement est terminé mais la lumière ne s'allume pas"

    Appuie une fois sur le bouton **EN** de la carte. La carte redémarre et le code commence à s'exécuter.

[:material-arrow-right-circle: Étape suivante : 7. Un module en code texte](first-module.md){ .md-button .md-button--primary }

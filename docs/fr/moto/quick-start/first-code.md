---
icon: material/code-braces
---

# 4. Ton premier code

Nous allons allumer les deux lumières de couleur de ta carte (RGB1 et RGB2) en **rouge, vert, bleu**, l'une après l'autre. Et quand la carte s'allume, le buzzer fera un petit « bip ».

## Comment fonctionne un code ?

Chaque code Arduino a deux parties :

```mermaid
flowchart LR
  A(["La carte s'allume"]) --> B["setup()<br/>S'exécute une fois<br/><i>Comme se préparer le matin</i>"]
  B --> C["loop()<br/>Se répète sans fin<br/><i>Comme ce que tu fais chaque jour</i>"]
  C --> C
```

* **`setup()`** : s'exécute **une seule fois** quand la carte s'allume. On s'y prépare : « préparer les lumières », par exemple.
* **`loop()`** : s'exécute ensuite **encore et encore, sans s'arrêter**. Le vrai travail se fait ici.

## Écrire le code

Ouvre un nouveau croquis dans l'Arduino IDE : **Fichier > Nouveau croquis** (**File > New Sketch**). Efface tout ce qu'il contient et colle le code ci-dessous.

```cpp title="RenkRenk.ino"
#include <Pinoo.h>   // Charger la bibliothèque Pinoo

// Les 2 lumières de couleur de la carte (RGB1 et RGB2)
Pinoo_RgbLed isiklar(PINOO_INTERNAL_RGB, 2);
// Le buzzer de la carte
Pinoo_Buzzer buzzer(PINOO_INTERNAL_BUZZER, PASSIVE_BUZZER);

void setup() {
  isiklar.begin();            // Préparer les lumières
  isiklar.setBrightness(40);  // Luminosité : de 0 (éteint) à 255 (très lumineux)
  buzzer.begin();
  buzzer.playTone(880, 200);  // Un petit « bip » au démarrage (880 Hz, 200 millisecondes)
}

void loop() {
  isiklar.setColorAll(255, 0, 0);  // Allumer en rouge
  delay(1000);                     // Attendre 1 seconde

  isiklar.setColorAll(0, 255, 0);  // Allumer en vert
  delay(1000);

  isiklar.setColorAll(0, 0, 255);  // Allumer en bleu
  delay(1000);
}
```

!!! info "Que veulent dire les trois nombres ?"

    Les trois nombres dans `setColorAll(255, 0, 0)` indiquent, dans l'ordre, la force de la lumière **rouge, verte et bleue**. Chacun va de 0 à 255. Tu mélanges les lumières comme tu mélangerais des peintures !

## Téléverser le code sur la carte

<div class="pinoo-steps" markdown>

### Enregistrer

Enregistre ton code avec **Fichier > Enregistrer** (**File > Save**). Tu peux l'appeler **RenkRenk**.

### Vérifier :material-check:

Appuie sur le bouton **✓ Vérifier** (**Verify**) dans la barre du haut. Si tu vois un texte qui commence par `Sketch uses ... bytes` dans la fenêtre de sortie en bas, ton code n'a pas d'erreur.

### Téléverser :material-arrow-right:

Appuie sur le bouton **→ Téléverser** (**Upload**). Le code passe par le câble jusqu'à ta carte. Quand tu vois **Done uploading** (**Téléversement terminé**) en bas, le téléversement est fini ! :tada:

</div>

## Que doit-il se passer ?

La carte fait **« bip »** une fois, puis ses deux lumières s'allument en **rouge → vert → bleu** et recommencent sans fin. :red_circle: :green_circle: :blue_circle:

Bravo, tu as écrit ton premier code et tu l'as téléversé sur la carte ! :partying_face:

## Apprendre en expérimentant

??? example "Expérience 1 : d'autres couleurs"

    `255, 255, 0` donne du jaune, `255, 100, 0` de l'orange, `150, 0, 255` du violet et `0, 0, 0` veut dire éteint. Change les nombres et téléverse le code de nouveau.

??? example "Expérience 2 : une autre note"

    Change le `880` dans `playTone(880, 200)`. Les petits nombres font un son grave, les grands nombres un son aigu. `262` est la note « do ».

## Un problème ?

??? question "Erreur « Pinoo.h: No such file or directory »"

    La carte **Pinoo Moto** n'est pas sélectionnée, ou le paquet Pinoo n'est pas installé. Reviens à [l'étape 2](install.md) et au [choix de la carte à l'étape 3](connect.md).

??? question "« avrdude: ... not in sync » ou « programmer is not responding »"

    Le mauvais port est sélectionné, ou le câble ne transfère pas de données. Choisis le bon port dans **Outils > Port** ; si ça ne marche pas, essaie un autre câble. Si un module **ESP-01** est branché sur la carte, retire-le : il utilise la même ligne pendant le téléversement du code.

[:material-arrow-right-circle: Étape suivante : 5. Ton premier module](first-module.md){ .md-button .md-button--primary }

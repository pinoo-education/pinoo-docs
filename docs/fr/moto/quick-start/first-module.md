---
icon: material/puzzle
---

# 5. Ton premier module

Maintenant, nous allons brancher **une LED et un bouton** sur la carte. Tant que tu appuies sur le bouton, la LED reste allumée ; quand tu le relâches, elle s'éteint. Comme une sonnette !

## Comment brancher un module ?

1. Branche un bout du câble sur le **module** et l'autre sur un **port de la carte**.
2. Le petit clip au bout ne rentre que dans un sens. Pousse jusqu'à entendre un **« clic »**.
3. Pour le retirer, appuie sur le clip, puis tire. Ne tire pas de force sur le câble.

!!! warning "Débranche le câble de la carte pendant que tu branches les modules"

    Le plus sûr est de débrancher le câble USB de la carte avant de brancher ou de retirer des modules. Rebranche le câble une fois terminé.

## Branchement

* Branche le module LED sur le **port 1**.
* Branche le module bouton sur le **port 2**.

```mermaid
flowchart LR
  B["Bouton<br/>Port 2"] -- "appuyé ?" --> E["Pinoo Moto<br/>décide"]
  E -- "allumer / éteindre" --> L["LED<br/>Port 1"]
```

## Écrire et téléverser le code

```cpp title="ButonluLed.ino"
#include <Pinoo.h>

Pinoo_Button buton(DOOR2);   // Bouton sur le port 2
Pinoo_Led led(DOOR1);        // LED sur le port 1

void setup() {
  buton.begin();
  led.begin();
}

void loop() {
  if (buton.isPressed()) {   // Si le bouton est appuyé...
    led.turnOn();            // ...allumer la LED
  } else {                   // Sinon...
    led.turnOff();           // ...éteindre la LED
  }
}
```

Appuie sur **Vérifier** :material-check: et **Téléverser** :material-arrow-right:.

!!! info "Que veut dire DOOR1 ?"

    **DOOR** veut dire **porte** en anglais : dans le code Pinoo, les ports s'appellent des « portes ». `DOOR1` veut dire « port 1 ». Si tu branches le module sur un autre port, change aussi le numéro dans le code.

## Que doit-il se passer ?

Quand tu appuies sur le bouton, la LED doit **s'allumer** ; quand tu le relâches, elle doit **s'éteindre**. :bulb:

Bravo ! Tu as fait un programme qui **détecte** le monde autour de la carte (le bouton) et qui **y réagit** (la LED).

## Essaie toi-même

??? example "Défi : un bouton à l'envers"

    Fais en sorte que la LED **s'éteigne** quand tu appuies sur le bouton et **s'allume** quand tu le relâches. Indice : échange les lignes `turnOn` et `turnOff`.

??? question "Erreur de compilation E01, E02 ou E13"

    Tu as déclaré le module sur un port qui ne lui convient pas. Les ports 1 et 2 sont numériques, le port 3 est analogique, le port 4 est I2C. Pour la LED et le bouton, utilise `DOOR1` ou `DOOR2`.

[:material-arrow-right-circle: Étape suivante : 6. Ton premier moteur](first-motor.md){ .md-button .md-button--primary }

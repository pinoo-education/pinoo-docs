---
icon: material/puzzle
---

# 7. Un module en code texte

Tu as allumé les lumières de ta carte. Maintenant, nous allons **brancher un module sur la carte**. D'abord, nous ferons clignoter une LED, puis nous la contrôlerons avec un bouton.

## Comment brancher un module ?

Chaque module a un câble. Les deux bouts du câble ressemblent à une prise de câble téléphonique.

1. Branche un bout du câble sur le **module** et l'autre sur un **port de la carte**.
2. Le petit clip au bout est tourné vers le haut ou vers le bas et ne rentre que dans un sens. Pousse jusqu'à entendre un **« clic »**.
3. Pour le retirer, appuie sur le clip, puis tire. Ne tire pas de force sur le câble.

!!! warning "Débranche le câble de la carte pendant que tu branches les modules"

    Le plus sûr est de débrancher le câble USB de la carte avant de brancher ou de retirer des modules. Rebranche le câble une fois terminé.

## Projet 1 : une LED qui clignote :material-led-on:

<div class="grid" markdown>

<div markdown>

**Ce qu'il te faut**

* Module LED
* 1 câble de module

**Branchement**

Branche le module LED sur le **port 1**. Le port 1 est violet : il sert aux tâches allumer/éteindre.

</div>

```mermaid
flowchart LR
  K["Pinoo ESP32<br/>Port 1"] -- câble --> L["Module LED"]
```

</div>

Ouvre un nouveau croquis et colle ceci :

```cpp title="LedClignotante.ino"
#include <Pinoo.h>

Pinoo_Led led(DOOR1);   // Module LED sur le port 1

void setup() {
  led.begin();          // Préparer la LED
}

void loop() {
  led.turnOn();         // Allumer la LED
  delay(500);           // Attendre une demi-seconde
  led.turnOff();        // Éteindre la LED
  delay(500);
}
```

Appuie sur **Vérifier** :material-check: et **Téléverser** :material-arrow-right:. La LED doit clignoter toutes les demi-secondes. :bulb:

!!! info "Que veut dire DOOR1 ?"

    **DOOR** veut dire **porte** en anglais : dans le code Pinoo, les ports s'appellent des « portes ». `DOOR1` veut dire « port 1 ». Si tu branches la LED sur un autre port, change aussi le numéro dans le code : `DOOR2`, `DOOR3`…

## Projet 2 : la LED s'allume quand on appuie sur le bouton :material-gesture-tap-button:

Contrôlons maintenant la LED avec un bouton. Tant que tu appuies sur le bouton, la LED reste allumée ; quand tu le relâches, elle s'éteint. Comme une sonnette !

**Branchement :** laisse le module LED sur le **port 1**. Branche le module bouton sur le **port 2**.

```mermaid
flowchart LR
  B["Bouton<br/>Port 2"] -- "appuyé ?" --> E["Pinoo ESP32<br/>décide"]
  E -- "allumer / éteindre" --> L["LED<br/>Port 1"]
```

```cpp title="LedBouton.ino"
#include <Pinoo.h>

Pinoo_Button bouton(DOOR2);   // Bouton sur le port 2
Pinoo_Led led(DOOR1);         // LED sur le port 1

void setup() {
  bouton.begin();
  led.begin();
}

void loop() {
  if (bouton.isPressed()) {   // Si le bouton est appuyé...
    led.turnOn();             // ...allumer la LED
  } else {                    // Sinon...
    led.turnOff();            // ...éteindre la LED
  }
}
```

!!! info "Que veulent dire if et else ?"

    `if` veut dire **« si »** et `else` veut dire **« sinon »**. Le code raisonne ainsi : *« Si le bouton est appuyé, allume la LED ; sinon, éteins-la. »* Il vérifie cela des milliers de fois par seconde. C'est pour ça que la LED s'allume dès que tu appuies sur le bouton.

## Essaie toi-même

??? example "Défi 1 : un bouton à l'envers"

    Fais en sorte que la LED **s'éteigne** quand tu appuies sur le bouton et **s'allume** quand tu le relâches. Indice : échange les lignes `turnOn` et `turnOff`.

??? example "Défi 2 : un interrupteur marche/arrêt"

    Fais changer l'état de la LED à chaque appui : allumée au premier appui, éteinte au suivant. Indice : `led.toggle()` inverse l'état de la LED. Appelle `toggle()` quand le bouton est appuyé, puis attends que tu lèves le doigt :

    ```cpp
    void loop() {
      if (bouton.isPressed()) {
        led.toggle();                   // inverser l'état
        while (bouton.isPressed()) {}   // attendre qu'on relâche le bouton
        delay(50);
      }
    }
    ```

??? example "Défi 3 : une sonnette colorée"

    Utilise aussi les lumières de couleur de l'étape 6 : quand tu appuies sur le bouton, les lumières de la carte s'allument en **vert**, et quand tu le relâches, en **rouge**. Il faudra combiner les deux codes !

## Bravo ! :trophy:

Tu as réalisé tes premiers projets avec Pinoo ESP32. Maintenant, tu sais :

* :material-check-circle:{ .pinoo-ok } installer l'Arduino IDE,
* :material-check-circle:{ .pinoo-ok } brancher la carte à l'ordinateur,
* :material-check-circle:{ .pinoo-ok } écrire du code et le téléverser sur la carte,
* :material-check-circle:{ .pinoo-ok } brancher et utiliser des modules.

## Et ensuite ?

<div class="grid cards" markdown>

-   :material-puzzle-outline: **Les autres modules**

    ---

    Buzzer, capteur de lumière, capteur de distance et plus encore.

    [:octicons-arrow-right-24: Utiliser les modules](../modules/led.md)

-   :material-map-outline: **Plan de la carte**

    ---

    La liste complète : quel module va sur quel port.

    [:octicons-arrow-right-24: Plan de la carte Pinoo ESP32](../basics/board-map.md)

-   :material-wifi: **Se connecter à Internet**

    ---

    Connecte ta carte au Wi-Fi et vois tes données sur iot.pinoo.io.

    [:octicons-arrow-right-24: Connexion Wi-Fi](../iot-projects/wifi-provisioning.md)

</div>

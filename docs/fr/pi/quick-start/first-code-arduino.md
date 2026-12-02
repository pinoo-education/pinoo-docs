---
icon: material/code-braces
---

# 5. Premier code avec l'Arduino IDE

Ce que tu as fait avec des blocs, nous allons maintenant le faire **en écrivant**. L'Arduino IDE est déjà installé dans Pinoo OS. Laisse les modules comme à l'étape 4 : le **bouton sur le port 3**, la **LED sur le port 4**.

## Comment fonctionne le code ?

* **`setup()`** : s'exécute **une seule fois** quand la carte s'allume. C'est ici qu'on prépare tout.
* **`loop()`** : s'exécute ensuite **sans arrêt, encore et encore**. C'est ici que se fait le vrai travail.

## Écris le code

<div class="pinoo-steps" markdown>

### Ouvre l'Arduino IDE

Ouvre l'**Arduino IDE** depuis le bureau de Pinoo OS ou depuis l'écran Pinoo Welcome.

### Choisis la carte

Dans le menu **Outils > Carte**, choisis la carte **Pinoo Pi Hat**. La **méthode de téléversement** (Upload Method) doit être **Raspberry Pi Hat**.

![Le menu Outils de l'Arduino IDE : carte « Pinoo Pi Hat », Upload Method « Raspberry Pi Hat »](../assets/pi-arduino-kart-menusu.png){ width="640" loading=lazy }

### Colle le code

Ouvre une nouvelle page (**Fichier > Nouveau**), efface ce qu'il y a dedans et colle ce code :

```cpp title="ButonluLed.ino"
// Les noms des ports (PORT_3, PORT_4...) viennent de la définition de carte de la Pinoo Pi.

void setup() {
  pinMode(PORT_3, INPUT);    // Bouton sur le port 3
  pinMode(PORT_4, OUTPUT);   // LED sur le port 4
}

void loop() {
  if (digitalRead(PORT_3) == 1) {   // Si le bouton est appuyé...
    digitalWrite(PORT_4, 1);        // ...allumer la LED
  } else {                          // Sinon...
    digitalWrite(PORT_4, 0);        // ...éteindre la LED
  }
  delay(20);
}
```
![Le code ButonluLed dans l'Arduino IDE avec la sortie « Derleme tamamlandı » (compilation terminée)](../assets/pi-arduino-kod-derleme.png){ width="640" loading=lazy }


### Téléverse

Appuie sur les boutons **✓ Vérifier** puis **→ Téléverser**.

</div>

!!! info "Que veut dire PORT_3 ?"
    Sur la Pinoo Pi, chaque port a un nom dans le code : `PORT_1` … `PORT_8`. Sur les ports à deux broches, la deuxième broche est notée avec `B` (par exemple `PORT_8B`). Si tu branches le module sur un autre port, change aussi le nom dans le code. Pour la liste complète, regarde la page [Plan de la carte Pinoo Pi](../modules/board-map.md).

## Que doit-il se passer ?

Quand tu appuies sur le bouton, la LED doit **s'allumer**, et quand tu le relâches, elle doit **s'éteindre**, exactement comme avec les blocs. :bulb:

Bravo, tu as codé avec la Pinoo Pi à la fois avec des blocs et en écrivant ! :trophy:

## Et ensuite ?

<div class="grid cards" markdown>

-   :material-toy-brick-outline:{ .lg } **Modules**

    ***

    Lumière, son, distance, température... Comment utiliser chaque module.

    [:octicons-arrow-right-24: Utiliser les modules](../modules/board-map.md)

-   :material-palette:{ .lg } **Composants intégrés**

    ***

    LED RVB, buzzer, moteurs et récepteur IR.

    [:octicons-arrow-right-24: Utiliser les composants intégrés](../onboard/rgb-led.md)

-   :material-cloud-outline:{ .lg } **IoT**

    ***

    Vois les données de la Pinoo Pi sur iot.pinoo.io.

    [:octicons-arrow-right-24: Utilisation avec iot.pinoo.io](../iot/use-with-iot-pinoo-io.md)

</div>

---
icon: material/gesture-tap-button
---

# C'est quoi, le module bouton ? Comment l'utiliser ?

Le module bouton est l'élément d'entrée numérique mécanique le plus simple : il permet à l'utilisateur de donner une commande au système à la main. Quand tu appuies sur la touche, il ferme le circuit et envoie un signal logique à la carte. On l'utilise souvent comme déclencheur dans les projets de maison intelligente, comme manette dans les jeux, ou pour démarrer et arrêter des appareils.

!!! info "Info"

    **Ports où tu peux le brancher :** ports 1, 2, 3, 4, 5, 6, 7, 8, 9 (entrée numérique). Tu peux voir le plan des ports sur la page [Plan de la carte Pinoo ESP32](../basics/board-map.md).

![Le module bouton, mis en avant dans le tableau des modules Pinoo](../assets/modul-buton-modulu.jpg)

***

## 1. Branchement et broches

Ce module doit être branché sur un port (door) de la Pinoo ESP32 qui a les bonnes caractéristiques.

| Modèle de carte | Ports utilisables (Doors) |
| --- | --- |
| **Pinoo ESP32** | Ports 1, 2, 3, 4, 5, 6, 7, 8, 9 |

!!! warning "Attention"

    Le port 10 est la ligne I2C, ce module ne s'y branche pas.

### Schéma de branchement

```mermaid
graph LR
    PinooCard["Carte Pinoo ESP32"] -->|"Port numérique (1-4 ou 6-8)"| RJ11_Kablo["Câble de connexion RJ11"]
    RJ11_Kablo --> Modul["Module bouton"]
```

***

## 2. Utilisation avec le Pinoo SDK (Arduino C++)

Le code ci-dessous est un exemple préparé avec le **Pinoo SDK** pour ce module. Dans l'exemple, le bouton est branché sur le **port 2** et le module LED sur le **port 1**. Tu peux aussi l'ouvrir dans l'Arduino IDE par le chemin **Fichier > Exemples > Pinoo Modules > Pinoo\_ESP32 > Button** (**File > Examples > Pinoo Modules > Pinoo\_ESP32 > Button**).

```cpp
/**
 * @file Button.ino
 * @brief Pinoo ESP32 Shield — Exemple d'utilisation du module bouton.
 *
 * Cet exemple montre comment lire l'état du module bouton sur le port 2 et
 * commander le module LED sur le port 1 en fonction de ce bouton.
 *
 * ATTENTION : le port 1 (D16) et le port 2 (D17) acceptent les sorties et les entrées numériques.
 *
 * Bilingual (TR/EN) button example for Pinoo ESP32 Shield.
 */

#include <Pinoo.h>

#if !defined(ARDUINO_ARCH_ESP32)
  #error "Cet exemple est uniquement pour le Pinoo ESP32 Shield. / This example is only for Pinoo ESP32 Shield."
#endif

// Bouton sur le port 2 / Button on Port 2 (D17)
Pinoo_Button buton(DOOR2);

// LED sur le port 1 / LED on Port 1 (D16)
Pinoo_Led led(DOOR1);

void setup() {
  Serial.begin(115200);

  buton.begin(); // Préparer le bouton / Initialize button
  led.begin();   // Préparer la LED / Initialize LED
}

void loop() {
  // Vérifier si le bouton est appuyé / Check if button is pressed
  bool basili = buton.isPressed();

  if (basili) {
    led.turnOn(); // Si le bouton est appuyé, allumer la LED / Turn LED on if button is pressed
    Serial.println("Bouton appuyé / Button Pressed");
  } else {
    led.turnOff(); // Sinon, éteindre la LED / Turn LED off if released
  }

  delay(50);
}
```

### Que vas-tu voir ?

Dans l'exemple, le bouton est branché sur le port 2 et le module LED sur le port 1. Quand tu appuies sur le bouton, la LED s'allume et le Moniteur série (**Serial Monitor**, 115200 bauds) affiche `Bouton appuyé / Button Pressed`. Quand tu le relâches, la LED s'éteint.

***

## 3. Fonctions utilisées

| Fonction | Que fait-elle ? |
| --- | --- |
| `begin()` | Prépare la broche du bouton. |
| `isPressed()` | Renvoie `true` si on appuie sur le bouton. |
| `readValue()` | Donne la valeur brute du bouton (`1` ou `0`). |

***

## 4. Erreurs fréquentes

| Symptôme | Cause possible | Solution |
| --- | --- | --- |
| Erreur de compilation `E13` | Le module a été déclaré sur le port I2C (port 10) | Utilise un port entre `DOOR1` et `DOOR9` |
| Le module ne fonctionne pas | Le câble est branché sur le mauvais port, ou le port du code est différent | Compare le câble et le `DOORn` écrit dans le code |

***

## Étape suivante

Pour découvrir les autres modules, va à la partie [Utiliser les modules](led.md) ; pour voir quel module se branche sur quel port, regarde la page [Plan de la carte](../basics/board-map.md).

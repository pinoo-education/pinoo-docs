---
icon: material/led-on
---

# Qu'est-ce que le module LED ? Comment l'utiliser ?

Le module LED est l'élément de sortie le plus simple : il transforme l'électricité en lumière. Dans nos projets, on l'utilise pour avoir un signal visuel, pour montrer un état (allumé/éteint, erreur, etc.) ou pour faire un petit système d'éclairage.

!!! info "Info"

    **Ports où tu peux le brancher :** ports 1, 2, 3, 4, 6, 7, 8 (numérique). Tu peux voir le plan des ports sur la page [Plan de la carte Pinoo ESP32](../basics/board-map.md).

![Module LED, mis en évidence dans le tableau des modules Pinoo](../assets/modul-led-modulu.jpg)

***

## 1. Branchement et broches

Ce module doit être branché sur un port de la Pinoo ESP32 qui a les bonnes caractéristiques.

| Modèle de carte | Ports utilisables (Doors) |
| --- | --- |
| **Pinoo ESP32** | Ports 1, 2, 3, 4, 6, 7, 8 |

!!! warning "Attention"

    Les ports 5 et 9 peuvent seulement lire : ils ne peuvent pas envoyer de signal au module. Le port 10, lui, est la ligne I2C. Ce module ne se branche pas sur ces ports.

### Schéma de branchement

```mermaid
graph LR
    PinooCard["Carte Pinoo ESP32"] -->|"Port numérique (1-4 ou 6-8)"| RJ11_Kablo["Câble de connexion RJ11"]
    RJ11_Kablo --> Modul["Module LED"]
```

***

## 2. Utilisation avec le Pinoo SDK (Arduino C++)

Le code ci-dessous est un exemple pour ce module, écrit avec le **Pinoo SDK**. Dans l'exemple, le module est branché sur le **port 1**. Tu peux aussi l'ouvrir dans l'Arduino IDE par **Fichier > Exemples > Pinoo Modules > Pinoo\_ESP32 > Led** (**File > Examples > Pinoo Modules > Pinoo\_ESP32 > Led**).

```cpp
/**
 * @file Led.ino
 * @brief Pinoo ESP32 Shield — Exemple d'utilisation du module LED.
 *
 * Cet exemple montre comment faire clignoter (Blink) le module LED branché sur le port 1.
 *
 * Exemple de module LED pour Pinoo ESP32 Shield.
 */

#include <Pinoo.h>

#if !defined(ARDUINO_ARCH_ESP32)
  #error "Cet exemple est uniquement pour Pinoo ESP32 Shield."
#endif

// Module LED sur le port 1 (broche A = D16)
Pinoo_Led led(DOOR1);

void setup() {
  led.begin(); // Préparer le module LED
}

void loop() {
  // Allumer la LED
  led.turnOn();
  delay(1000);

  // Éteindre la LED
  led.turnOff();
  delay(1000);

  // Inverser l'état de la LED
  // (si elle est allumée, elle s'éteint ; si elle est éteinte, elle s'allume)
  led.toggle();
  delay(500);
  led.toggle();
  delay(500);
}
```

### Que vas-tu voir ?

La LED s'allume une seconde, puis s'éteint une seconde. Ensuite, avec `toggle()`, elle clignote deux fois pendant une demi-seconde.

***

## 3. Fonctions utilisées

| Fonction | Que fait-elle ? |
| --- | --- |
| `begin()` | Prépare la broche de la LED. On l'appelle une fois dans `setup()`. |
| `turnOn() / turnOff()` | Allume / éteint la LED. |
| `toggle()` | Inverse l'état de la LED. |
| `setBrightness(0-255)` | Règle la luminosité de la LED. |
| `isOn()` | Renvoie `true` si la LED est allumée. |

***

## 4. Erreurs fréquentes

| Problème | Cause possible | Solution |
| --- | --- | --- |
| Erreur de compilation `E13` | Le module a été déclaré sur un port qui n'est pas numérique (port 5, 9 ou 10) | Utilise `DOOR1`, `DOOR2`, `DOOR3`, `DOOR4`, `DOOR6`, `DOOR7` ou `DOOR8` |
| Le module ne fonctionne pas | Le câble est branché sur le mauvais port, ou le port dans le code est différent | Compare le câble avec le `DOORn` écrit dans le code |
| La LED ne s'allume jamais | `begin()` n'a pas été appelé, ou la LED est branchée à l'envers | Écris `led.begin()` dans `setup()` et vérifie le branchement du câble |

***

## Étape suivante

Pour découvrir les autres modules, va à la section [Utiliser les modules](led.md). Pour voir quel module se branche sur quel port, regarde la page [Plan de la carte](../basics/board-map.md).

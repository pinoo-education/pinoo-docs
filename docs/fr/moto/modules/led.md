---
icon: material/led-on
---

# Qu'est-ce que le module LED ? Comment l'utiliser ?

Le module LED est l'élément de sortie le plus simple : il transforme l'énergie électrique en lumière. Dans nos projets, on l'utilise pour avoir un retour visuel, pour montrer un état (allumé/éteint, erreur, etc.) ou pour faire un petit système d'éclairage.

!!! info "Info"

    **Ports où tu peux le brancher :** port 1, port 2 (numériques). Tu peux voir la carte des ports sur la page [Schéma de la carte Pinoo Moto](../basics/board-map.md).

![Les modules LED (vert, jaune, rouge) mis en évidence dans le tableau des modules Pinoo](../assets/moto-modul-led-modulu.jpg)

***

## 1. Branchement et broches

Ce module doit être branché sur un port de la Pinoo Moto qui a les bonnes caractéristiques.

| Modèle de carte | Ports utilisables |
| --------------- | ----------------- |
| **Pinoo Moto**  | Port 1, port 2    |

### Schéma de branchement

```mermaid
graph LR
    PinooCard["Carte Pinoo Moto"] -->|"Port 1 ou port 2 (violet-vert)"| RJ11_Kablo["Câble de connexion RJ11"]
    RJ11_Kablo --> Modul["Module LED"]
```

***

## 2. Utilisation avec le Pinoo SDK (Arduino C++)

Le code ci-dessous est un exemple pour ce module, écrit avec le **Pinoo SDK**. Dans l'exemple, le module est branché sur le **port 1**. Tu peux aussi l'ouvrir dans l'Arduino IDE depuis **Fichier > Exemples > Pinoo Modules > Pinoo\_Moto > Led** (**File > Examples > Pinoo Modules > Pinoo\_Moto > Led**).

```cpp
/**
 * @file Led.ino
 * @brief Exemple pour le module LED Pinoo.
 * 
 * Cet exemple montre comment commander un module LED branché sur le port 1 (Door 1).
 */

#include <Pinoo.h>

// Module LED branché sur le port 1
Pinoo_Led led(DOOR1);

void setup() {
  led.begin(); // Préparer la LED
}

void loop() {
  // Allumer la LED
  led.turnOn();
  delay(1000);

  // Éteindre la LED
  led.turnOff();
  delay(1000);

  // Inverser l'état de la LED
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

| Fonction               | Que fait-elle ?                                                    |
| ---------------------- | ------------------------------------------------------------------ |
| `begin()`              | Prépare la broche de la LED. On l'appelle une fois dans `setup()`. |
| `turnOn() / turnOff()` | Allume / éteint la LED.                                            |
| `toggle()`             | Inverse l'état de la LED.                                          |
| `setBrightness(0-255)` | Règle la luminosité de la LED.                                     |
| `isOn()`               | Renvoie `true` si la LED est allumée.                              |

***

## 4. Erreurs fréquentes

| Symptôme                    | Cause possible                                                      | Solution                                                              |
| --------------------------- | ------------------------------------------------------------------- | --------------------------------------------------------------------- |
| Erreur de compilation `E13` | Le module a été déclaré sur un port qui n'est pas numérique         | Utilise `DOOR1` ou `DOOR2`                                            |
| Le module ne fonctionne pas | Le câble est dans le mauvais port, ou le code indique un autre port | Compare le câble avec le `DOORn` écrit dans ton code                  |
| La LED ne s'allume jamais   | `begin()` n'a pas été appelée, ou la LED est branchée à l'envers    | Écris `led.begin()` dans `setup()` et vérifie le branchement du câble |

Pour plus de solutions, consulte la page [Dépannage](../troubleshooting.md).

***

## Étape suivante

Pour découvrir les autres modules, va à la section [Utilisation des modules](led.md). Pour voir quel module se branche sur quel port, consulte la page [Schéma de la carte](../basics/board-map.md).

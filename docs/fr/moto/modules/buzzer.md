---
icon: material/volume-high
---

# Qu'est-ce que le module buzzer ? Comment l'utiliser ?

Le module buzzer est un petit élément de sortie sonore que nous utilisons dans nos projets pour donner une alerte avec du son. On l'utilise dans les systèmes d'alarme, les comptes à rebours, ou pour réagir avec un son quand on appuie sur une touche.

!!! info "Info"

    **Ports où tu peux le brancher :** port 1, port 2 (numériques). Tu peux voir la carte des ports sur la page [Schéma de la carte Pinoo Moto](../basics/board-map.md).

![Le module buzzer mis en évidence dans le tableau des modules Pinoo](../assets/moto-modul-buzzer-modulu.jpg)

***

## 1. Branchement et broches

Ce module doit être branché sur un port de la Pinoo Moto qui a les bonnes caractéristiques.

| Modèle de carte | Ports utilisables |
| --------------- | ----------------- |
| **Pinoo Moto**  | Port 1, port 2    |

!!! warning "Attention"

    Ce module est un **buzzer actif** : il a son propre oscillateur, il sonne avec un seul ton fixe et peut seulement s'allumer ou s'éteindre. On ne peut pas changer sa fréquence. Pour le module branché sur un port, il suffit d'écrire `Pinoo_Buzzer buzzer(DOOR2);` : le type actif est choisi automatiquement. Si tu veux jouer une mélodie avec différentes fréquences, utilise le **buzzer passif intégré** de la carte, voir [Buzzer intégré](../onboard/buzzer.md).

### Schéma de branchement

```mermaid
graph LR
    PinooCard["Carte Pinoo Moto"] -->|"Port 1 ou port 2 (violet-vert)"| RJ11_Kablo["Câble de connexion RJ11"]
    RJ11_Kablo --> Modul["Module buzzer"]
```

***

## 2. Utilisation avec le Pinoo SDK (Arduino C++)

Le code ci-dessous est un exemple pour ce module, écrit avec le **Pinoo SDK**. Dans l'exemple, le module est branché sur le **port 2**. Tu peux aussi l'ouvrir dans l'Arduino IDE depuis **Fichier > Exemples > Pinoo Modules > Pinoo\_Moto > Buzzer** (**File > Examples > Pinoo Modules > Pinoo\_Moto > Buzzer**).

```cpp
/**
 * @file Buzzer.ino
 * @brief Exemple pour le module buzzer Pinoo.
 * 
 * Cet exemple montre comment commander le module buzzer (buzzer actif) branché sur le port 2 (Door 2).
 * Un buzzer actif sonne avec un seul ton fixe, il peut seulement s'allumer et s'éteindre.
 * Le buzzer intégré à la carte est passif et peut jouer des mélodies à différentes fréquences :
 * pour lui, regarde l'exemple Internal_Components.
 */

#include <Pinoo.h>

// Module buzzer branché sur le port 2
// Un port (Door) veut dire le module externe : le buzzer actif (ACTIVE_BUZZER) est choisi automatiquement.
Pinoo_Buzzer buzzer(DOOR2);

void setup() {
  buzzer.begin(); // Préparer le buzzer
}

void loop() {
  // Allumer le buzzer
  buzzer.turnOn();
  delay(500);

  // Éteindre le buzzer
  buzzer.turnOff();
  delay(500);

  // Un petit bip de 200 ms
  // (sur un buzzer actif, la fréquence est ignorée)
  buzzer.playTone(1000, 200);
  delay(1000);
}
```

### Que vas-tu voir ?

Le buzzer sonne une demi-seconde, se tait une demi-seconde, puis joue un petit bip de 200 millisecondes et attend une seconde.

***

## 3. Fonctions utilisées

| Fonction                  | Que fait-elle ?                                                                          |
| ------------------------- | ---------------------------------------------------------------------------------------- |
| `begin()`                 | Prépare la broche du buzzer.                                                             |
| `turnOn()`                | Allume le buzzer (il sonne sans arrêt).                                                  |
| `turnOff() / stop()`      | Éteint le buzzer.                                                                        |
| `playTone(fréquence, durée)` | Sonne pendant la durée indiquée (ms), puis attend. Sur un buzzer actif, la fréquence est ignorée. |

***

## 4. Erreurs fréquentes

| Symptôme                                   | Cause possible                                                      | Solution                                                   |
| ------------------------------------------ | ------------------------------------------------------------------- | ---------------------------------------------------------- |
| Erreur de compilation `E13`                | Le module a été déclaré sur un port qui n'est pas numérique         | Utilise `DOOR1` ou `DOOR2`                                 |
| Le module ne fonctionne pas                | Le câble est dans le mauvais port, ou le code indique un autre port | Compare le câble avec le `DOORn` écrit dans ton code       |
| Pas de mélodie, toujours le même son       | Le module est un buzzer actif, sa fréquence ne peut pas changer     | Pour une mélodie, utilise le buzzer passif intégré à la carte |

Pour plus de solutions, consulte la page [Dépannage](../troubleshooting.md).

***

## Étape suivante

Pour découvrir les autres modules, va à la section [Utilisation des modules](led.md). Pour voir quel module se branche sur quel port, consulte la page [Schéma de la carte](../basics/board-map.md).

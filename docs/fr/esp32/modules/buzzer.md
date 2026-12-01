---
icon: material/volume-high
---

# C'est quoi, le module buzzer ? Comment l'utiliser ?

Le module buzzer est un petit élément de sortie sonore que nous utilisons dans nos projets pour jouer des alertes sonores ou des mélodies. On l'utilise dans les systèmes d'alarme, les comptes à rebours, ou pour réagir par un son quand on appuie sur une touche.

!!! info "Info"

    **Ports où tu peux le brancher :** ports 1, 2, 3, 4, 6, 7, 8 (numériques). Tu peux voir le plan des ports sur la page [Plan de la carte Pinoo ESP32](../basics/board-map.md).

![Le module buzzer, mis en avant dans le tableau des modules Pinoo](../assets/modul-buzzer-modulu.jpg)

***

## 1. Branchement et broches

Ce module doit être branché sur un port (door) de la Pinoo ESP32 qui a les bonnes caractéristiques.

| Modèle de carte | Ports utilisables (Doors) |
| --- | --- |
| **Pinoo ESP32** | Ports 1, 2, 3, 4, 6, 7, 8 |

!!! info "Info"

    Ce module est un **buzzer actif** : il a son propre oscillateur, il sonne sur une seule note fixe et peut seulement être allumé ou éteint ; on ne peut pas changer sa fréquence. Pour un module branché sur un port, il te suffit d'écrire `Pinoo_Buzzer buzzer(DOOR3);` : le type actif est choisi automatiquement.

!!! warning "Attention"

    Les ports 5 et 9 sont seulement des ports d'entrée : ils ne peuvent pas envoyer de signal au module. Le port 10, lui, est la ligne I2C. Ce module ne se branche pas sur ces ports.

### Schéma de branchement

```mermaid
graph LR
    PinooCard["Carte Pinoo ESP32"] -->|"Port numérique (1-4 ou 6-8)"| RJ11_Kablo["Câble de connexion RJ11"]
    RJ11_Kablo --> Modul["Module buzzer"]
```

***

## 2. Utilisation avec le Pinoo SDK (Arduino C++)

Le code ci-dessous est un exemple préparé avec le **Pinoo SDK** pour ce module. Dans l'exemple, le module est branché sur le **port 3**. Tu peux aussi l'ouvrir dans l'Arduino IDE par le chemin **Fichier > Exemples > Pinoo Modules > Pinoo\_ESP32 > Buzzer** (**File > Examples > Pinoo Modules > Pinoo\_ESP32 > Buzzer**).

```cpp
/**
 * @file Buzzer.ino
 * @brief Pinoo ESP32 Shield — Exemple d'utilisation du module buzzer.
 *
 * Cet exemple montre comment commander le module buzzer (buzzer actif) branché sur le port 3.
 * Le buzzer actif sonne sur une seule note fixe, il peut seulement être allumé et éteint.
 * Quand on donne un port (DOOR), le SDK choisit automatiquement le buzzer actif.
 *
 * Bilingual (TR/EN) active buzzer module example for Pinoo ESP32 Shield.
 * The Buzzer module is an active buzzer: a single fixed tone, on/off only.
 */

#include <Pinoo.h>

#if !defined(ARDUINO_ARCH_ESP32)
  #error "Cet exemple est uniquement pour le Pinoo ESP32 Shield. / This example is only for Pinoo ESP32 Shield."
#endif

// Module buzzer sur le port 3 / Buzzer module on Port 3 (Pin A = D18)
Pinoo_Buzzer buzzer(DOOR3);

void setup() {
  buzzer.begin(); // Préparer le buzzer / Initialize buzzer
}

void loop() {
  // Allumer le buzzer / Turn the buzzer on
  buzzer.turnOn();
  delay(500);

  // Éteindre le buzzer / Turn the buzzer off
  buzzer.turnOff();
  delay(500);

  // Un petit bip de 200 ms / A short 200 ms beep
  // (avec un buzzer actif, la fréquence est ignorée / the frequency is ignored on an active buzzer)
  buzzer.playTone(1000, 200);
  delay(1000);
}
```

### Que vas-tu voir ?

Le buzzer sonne pendant une demi-seconde, se tait pendant une demi-seconde, puis joue un petit bip de 200 millisecondes et attend une seconde.

***

## 3. Fonctions utilisées

| Fonction | Que fait-elle ? |
| --- | --- |
| `begin()` | Prépare la broche du buzzer. |
| `turnOn()` | Allume le buzzer (il sonne sans arrêt). |
| `turnOff() / stop()` | Éteint le buzzer. |
| `playTone(fréquence, durée)` | Sonne pendant la durée indiquée (en ms) et attend. Avec un buzzer actif, la valeur de fréquence est ignorée. |

***

## 4. Erreurs fréquentes

| Symptôme | Cause possible | Solution |
| --- | --- | --- |
| Erreur de compilation `E13` | Le module a été déclaré sur un port qui n'est pas numérique (port 5, 9 ou 10) | Utilise `DOOR1`, `DOOR2`, `DOOR3`, `DOOR4`, `DOOR6`, `DOOR7` ou `DOOR8` |
| Le module ne fonctionne pas | Le câble est branché sur le mauvais port, ou le port du code est différent | Compare le câble et le `DOORn` écrit dans le code |
| Pas de mélodie, toujours le même son | Le module est un buzzer actif, on ne peut pas changer sa fréquence | Pour jouer différentes notes, il faut un buzzer passif. La Pinoo ESP32 n'a pas de buzzer intégré |

***

## Étape suivante

Pour découvrir les autres modules, va à la partie [Utiliser les modules](led.md) ; pour voir quel module se branche sur quel port, regarde la page [Plan de la carte](../basics/board-map.md).

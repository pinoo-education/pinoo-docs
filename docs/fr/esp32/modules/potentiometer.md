---
icon: material/knob
---

# Qu'est-ce qu'un potentiomètre ? Comment l'utiliser ?

Le module potentiomètre est une résistance réglable : quand tu tournes son bouton avec la main, sa résistance change. C'est un élément d'entrée analogique qui fonctionne en changeant la tension qui arrive à la carte. On l'utilise beaucoup comme commande : pour les articulations des bras robots, pour monter ou baisser le son ou la luminosité comme sur une radio, et dans toutes sortes de jeux.

!!! info "Info"

    **Ports où tu peux le brancher :** ports 5, 6, 7, 8, 9 (analogique). Tu peux voir le plan des ports sur la page [Plan de la carte Pinoo ESP32](../basics/board-map.md).

![Potentiomètre, mis en évidence dans le tableau des modules Pinoo](../assets/modul-potansiyometre.jpg)

***

## 1. Branchement et broches

Ce module doit être branché sur un port de la Pinoo ESP32 qui a les bonnes caractéristiques.

| Modèle de carte | Ports utilisables (Doors) |
| --- | --- |
| **Pinoo ESP32** | Ports 5, 6, 7, 8, 9 |

!!! warning "Attention"

    Quand le Wi-Fi est allumé, on ne peut pas faire de lecture analogique sur les **ports 6 et 7** (ces ports sont reliés à l'ADC2, que le Wi-Fi utilise aussi). Dans les projets connectés à Internet, branche ce module sur le **port 5, 8 ou 9**.

### Schéma de branchement

```mermaid
graph LR
    PinooCard["Carte Pinoo ESP32"] -->|"Port analogique (5, 6, 7, 8, 9)"| RJ11_Kablo["Câble de connexion RJ11"]
    RJ11_Kablo --> Modul["Potentiomètre"]
```

***

## 2. Utilisation avec le Pinoo SDK (Arduino C++)

Le code ci-dessous est un exemple pour ce module, écrit avec le **Pinoo SDK**. Dans l'exemple, le module est branché sur le **port 5**. Tu peux aussi l'ouvrir dans l'Arduino IDE par **Fichier > Exemples > Pinoo Modules > Pinoo\_ESP32 > Potentiometer** (**File > Examples > Pinoo Modules > Pinoo\_ESP32 > Potentiometer**).

```cpp
/**
 * @file Potentiometer.ino
 * @brief Pinoo ESP32 Shield — Exemple d'utilisation du module potentiomètre.
 *
 * Cet exemple montre comment lire la valeur analogique du module potentiomètre
 * branché sur le port 5.
 *
 * ATTENTION : le port 5 (D36) est une broche analogique qui peut seulement lire (input-only).
 * Le SDK met automatiquement la résolution de 12 bits de l'ADC sur 10 bits (0-1023).
 *
 * Exemple de potentiomètre pour Pinoo ESP32 Shield.
 */

#include <Pinoo.h>

#if !defined(ARDUINO_ARCH_ESP32)
  #error "Cet exemple est uniquement pour Pinoo ESP32 Shield."
#endif

// Potentiomètre sur le port 5 (D36, analogique, lecture seule)
Pinoo_Potentiometer pot(DOOR5);

void setup() {
  Serial.begin(115200);
  pot.begin(); // Préparer le potentiomètre
}

void loop() {
  // Lire la valeur analogique brute et la position en pourcentage (0-100 %)
  int hamDeger = pot.readValue();
  int yuzde = pot.getValuePercentage();

  Serial.print("Valeur brute : ");
  Serial.print(hamDeger);
  Serial.print(" | Position : ");
  Serial.print(yuzde);
  Serial.println("%");

  delay(200);
}
```

### Que vas-tu voir ?

Dans le Moniteur série (**Serial Monitor**, 115200 bauds), tu lis la valeur brute et la position du bouton (en pourcentage). Quand tu tournes le bouton, la valeur change.

***

## 3. Fonctions utilisées

| Fonction | Que fait-elle ? |
| --- | --- |
| `begin()` | Prépare la broche du potentiomètre. |
| `readValue()` | Donne la valeur analogique brute. |
| `getValuePercentage()` | Donne la position du bouton en pourcentage (%). |

***

## 4. Erreurs fréquentes

| Problème | Cause possible | Solution |
| --- | --- | --- |
| Erreur de compilation `E01` | Le module a été déclaré sur un port qui n'est pas analogique | Utilise `DOOR5`, `DOOR8` ou `DOOR9` |
| Le module ne fonctionne pas | Le câble est branché sur le mauvais port, ou le port dans le code est différent | Compare le câble avec le `DOORn` écrit dans le code |

***

## Étape suivante

Pour découvrir les autres modules, va à la section [Utiliser les modules](led.md). Pour voir quel module se branche sur quel port, regarde la page [Plan de la carte](../basics/board-map.md).

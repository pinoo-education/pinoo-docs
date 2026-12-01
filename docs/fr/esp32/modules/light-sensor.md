---
icon: material/brightness-6
---

# Qu'est-ce que le capteur de lumière ? Comment l'utiliser ?

Le capteur de lumière (LDR, Light Dependent Resistor ou photorésistance) est un capteur d'entrée analogique. Sa résistance change selon la quantité de lumière qu'il reçoit (sa valeur en lux) : il peut ainsi savoir s'il fait clair ou sombre autour de lui. On l'utilise souvent dans des projets de lampadaire intelligent, des circuits qui détectent le jour et la nuit, ou des panneaux solaires qui suivent la lumière.

!!! info "Info"

    **Ports où tu peux le brancher :** ports 5, 6, 7, 8, 9 (analogique). Tu peux voir le plan des ports sur la page [Plan de la carte Pinoo ESP32](../basics/board-map.md).

![Capteur de lumière, mis en évidence dans le tableau des modules Pinoo](../assets/modul-isik-siddeti-sensoru.jpg)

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
    RJ11_Kablo --> Modul["Capteur de lumière"]
```

***

## 2. Utilisation avec le Pinoo SDK (Arduino C++)

Le code ci-dessous est un exemple pour ce module, écrit avec le **Pinoo SDK**. Dans l'exemple, le module est branché sur le **port 5**. Tu peux aussi l'ouvrir dans l'Arduino IDE par **Fichier > Exemples > Pinoo Modules > Pinoo\_ESP32 > Ldr** (**File > Examples > Pinoo Modules > Pinoo\_ESP32 > Ldr**).

```cpp
/**
 * @file Ldr.ino
 * @brief Pinoo ESP32 Shield — Exemple d'utilisation du capteur LDR (lumière).
 *
 * Cet exemple montre comment lire l'intensité de la lumière avec le module LDR branché sur le port 5.
 *
 * ATTENTION : le port 5 (D36) est une broche analogique qui peut seulement lire (input-only) :
 * on ne l'utilise que pour lire des capteurs. La valeur 12 bits de l'ADC de l'ESP32
 * est mise automatiquement sur 10 bits (0-1023).
 *
 * Exemple de capteur LDR (lumière) pour Pinoo ESP32 Shield.
 */

#include <Pinoo.h>

#if !defined(ARDUINO_ARCH_ESP32)
  #error "Cet exemple est uniquement pour Pinoo ESP32 Shield."
#endif

// Capteur LDR sur le port 5 (D36, analogique, lecture seule)
Pinoo_Ldr ldr(DOOR5);

void setup() {
  Serial.begin(115200);
  ldr.begin(); // Préparer le capteur
}

void loop() {
  // Lire la valeur analogique brute et le pourcentage de lumière (0-100 %)
  int hamDeger = ldr.readValue();
  int yuzde = ldr.getLightPercentage();

  Serial.print("Valeur brute : ");
  Serial.print(hamDeger);
  Serial.print(" | Lumière : ");
  Serial.print(yuzde);
  Serial.println("%");

  delay(300);
}
```

### Que vas-tu voir ?

Dans le Moniteur série (**Serial Monitor**, 115200 bauds), tu lis la valeur brute et le pourcentage de lumière. Quand tu couvres le capteur avec ta main, la valeur change.

***

## 3. Fonctions utilisées

| Fonction | Que fait-elle ? |
| --- | --- |
| `begin()` | Prépare la broche du capteur. |
| `readValue()` | Donne la valeur analogique brute. |
| `getLightPercentage()` | Donne le niveau de lumière en pourcentage (%). |

***

## 4. Erreurs fréquentes

| Problème | Cause possible | Solution |
| --- | --- | --- |
| Erreur de compilation `E01` | Le module a été déclaré sur un port qui n'est pas analogique | Utilise `DOOR5`, `DOOR8` ou `DOOR9` |
| Le module ne fonctionne pas | Le câble est branché sur le mauvais port, ou le port dans le code est différent | Compare le câble avec le `DOORn` écrit dans le code |

***

## Étape suivante

Pour découvrir les autres modules, va à la section [Utiliser les modules](led.md). Pour voir quel module se branche sur quel port, regarde la page [Plan de la carte](../basics/board-map.md).

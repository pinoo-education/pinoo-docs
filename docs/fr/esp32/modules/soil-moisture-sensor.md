---
icon: material/sprout
---

# Qu'est-ce que le capteur d'humidité du sol ? Comment l'utiliser ?

Le capteur d'humidité du sol (Soil Moisture Sensor) est un capteur d'entrée analogique qui sert à mesurer la quantité d'eau dans la terre (son niveau d'humidité). Ses deux pointes (sondes) mesurent la résistance de l'eau présente dans la terre. On l'utilise souvent dans les systèmes d'arrosage intelligents, les projets de suivi d'un pot de fleurs et l'automatisation agricole.

!!! info "Info"

    **Ports où tu peux le brancher :** ports 5, 6, 7, 8, 9 (analogique). Tu peux voir le plan des ports sur la page [Plan de la carte Pinoo ESP32](../basics/board-map.md).

![Capteur d'humidité du sol, mis en évidence dans le tableau des modules Pinoo](../assets/modul-toprak-nem-sensoru.jpg)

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
    RJ11_Kablo --> Modul["Capteur d'humidité du sol"]
```

***

## 2. Utilisation avec le Pinoo SDK (Arduino C++)

Le code ci-dessous est un exemple pour ce module, écrit avec le **Pinoo SDK**. Dans l'exemple, le module est branché sur le **port 9**. Tu peux aussi l'ouvrir dans l'Arduino IDE par **Fichier > Exemples > Pinoo Modules > Pinoo\_ESP32 > SoilMoisture** (**File > Examples > Pinoo Modules > Pinoo\_ESP32 > SoilMoisture**).

```cpp
/**
 * @file SoilMoisture.ino
 * @brief Pinoo ESP32 Shield — Exemple d'utilisation du capteur d'humidité du sol.
 *
 * Cet exemple montre comment lire le taux d'humidité de la terre (%) avec le
 * capteur d'humidité du sol (Soil Moisture) branché sur le port 9.
 *
 * ATTENTION : le port 9 (D34) est une broche analogique qui peut seulement lire (input-only) :
 * on ne l'utilise que pour lire des capteurs. La valeur 12 bits de l'ADC de l'ESP32
 * est mise automatiquement sur 10 bits (0-1023).
 *
 * Exemple de capteur d'humidité du sol pour Pinoo ESP32 Shield.
 */

#include <Pinoo.h>

#if !defined(ARDUINO_ARCH_ESP32)
  #error "Cet exemple est uniquement pour Pinoo ESP32 Shield."
#endif

// Capteur d'humidité du sol sur le port 9 (D34, analogique, lecture seule)
Pinoo_SoilMoisture nemSensoru(DOOR9);

void setup() {
  Serial.begin(115200);
  nemSensoru.begin(); // Préparer le capteur
}

void loop() {
  // Lire la valeur brute et le pourcentage d'humidité (0-100 %)
  int hamDeger = nemSensoru.readValue();
  int yuzde = nemSensoru.getMoisturePercentage();

  Serial.print("Valeur brute : ");
  Serial.print(hamDeger);
  Serial.print(" | Humidité du sol : ");
  Serial.print(yuzde);
  Serial.println("%");

  delay(500);
}
```

### Que vas-tu voir ?

Dans le Moniteur série (**Serial Monitor**, 115200 bauds), tu lis la valeur brute et l'humidité du sol (en pourcentage). Quand tu enfonces les sondes dans de la terre mouillée, la valeur change.

***

## 3. Fonctions utilisées

| Fonction | Que fait-elle ? |
| --- | --- |
| `begin()` | Prépare la broche du capteur. |
| `readValue()` | Donne la valeur analogique brute. |
| `getMoisturePercentage()` | Donne l'humidité en pourcentage (%). |

***

## 4. Erreurs fréquentes

| Problème | Cause possible | Solution |
| --- | --- | --- |
| Erreur de compilation `E01` | Le module a été déclaré sur un port qui n'est pas analogique | Utilise `DOOR5`, `DOOR8` ou `DOOR9` |
| Le module ne fonctionne pas | Le câble est branché sur le mauvais port, ou le port dans le code est différent | Compare le câble avec le `DOORn` écrit dans le code |

***

## Étape suivante

Pour découvrir les autres modules, va à la section [Utiliser les modules](led.md). Pour voir quel module se branche sur quel port, regarde la page [Plan de la carte](../basics/board-map.md).

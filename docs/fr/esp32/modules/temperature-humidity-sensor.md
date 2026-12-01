---
icon: material/thermometer
---

# Qu'est-ce que le capteur de température et d'humidité ? Comment l'utiliser ?

Le capteur de température et d'humidité (DHT11) est un module d'entrée numérique qui mesure la température (°C) et l'humidité relative (%) de l'air autour de lui. Avec un seul module, tu obtiens deux informations différentes. On l'utilise dans des projets comme une station météo, une serre intelligente ou le suivi du climat d'une pièce.

!!! info "Info"

    **Ports où tu peux le brancher :** ports 1, 2, 3, 4, 6, 7, 8 (numérique). Tu peux voir le plan des ports sur la page [Plan de la carte Pinoo ESP32](../basics/board-map.md).

![Capteur de température et d'humidité, mis en évidence dans le tableau des modules Pinoo](../assets/modul-sicaklik-nem-sensoru.jpg)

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
    RJ11_Kablo --> Modul["Capteur de température et d'humidité"]
```

***

## 2. Utilisation avec le Pinoo SDK (Arduino C++)

Le code ci-dessous est un exemple pour ce module, écrit avec le **Pinoo SDK**. Dans l'exemple, le module est branché sur le **port 3**. Tu peux aussi l'ouvrir dans l'Arduino IDE par **Fichier > Exemples > Pinoo Modules > Pinoo\_ESP32 > TempHumidity** (**File > Examples > Pinoo Modules > Pinoo\_ESP32 > TempHumidity**).

```cpp
/**
 * @file TempHumidity.ino
 * @brief Pinoo ESP32 Shield — Exemple du capteur de température et d'humidité (DHT).
 *
 * Cet exemple montre comment lire la température (°C) et l'humidité (%) de l'air
 * avec le capteur de température et d'humidité (DHT11/DHT22) branché sur le port 3.
 *
 * ATTENTION : les capteurs DHT communiquent en numérique dans les deux sens.
 * Le port 3 (D18/D19) convient pour cela.
 *
 * Exemple de capteur de température et d'humidité DHT pour Pinoo ESP32 Shield.
 */

#include <Pinoo.h>

#if !defined(ARDUINO_ARCH_ESP32)
  #error "Cet exemple est uniquement pour Pinoo ESP32 Shield."
#endif

// Capteur de température et d'humidité sur le port 3 (D18)
Pinoo_TempHumidity dht(DOOR3);

void setup() {
  Serial.begin(115200);
  dht.begin(); // Préparer le capteur
}

void loop() {
  // Lire les valeurs du capteur
  if (dht.read()) {
    float sicaklik = dht.getTemperature();
    float nem = dht.getHumidity();

    Serial.print("Température : ");
    Serial.print(sicaklik);
    Serial.print(" *C | Humidité : ");
    Serial.print(nem);
    Serial.println(" %");
  } else {
    Serial.println("Erreur de lecture du DHT !");
  }

  delay(2000);
}
```

### Que vas-tu voir ?

Dans le Moniteur série (**Serial Monitor**, 115200 bauds), la température (°C) et l'humidité (%) s'affichent toutes les deux secondes. Si la mesure échoue, tu vois `Erreur de lecture du DHT !`.

***

## 3. Fonctions utilisées

| Fonction | Que fait-elle ? |
| --- | --- |
| `begin()` | Prépare le capteur. |
| `read()` | Fait une mesure. Renvoie `true` si elle a réussi. |
| `getTemperature()` | Donne la température de la dernière mesure (°C). |
| `getHumidity()` | Donne l'humidité de la dernière mesure (%). |

***

## 4. Erreurs fréquentes

| Problème | Cause possible | Solution |
| --- | --- | --- |
| Erreur de compilation `E13` | Le module a été déclaré sur un port qui n'est pas numérique (port 5, 9 ou 10) | Utilise `DOOR1`, `DOOR2`, `DOOR3`, `DOOR4`, `DOOR6`, `DOOR7` ou `DOOR8` |
| Le module ne fonctionne pas | Le câble est branché sur le mauvais port, ou le port dans le code est différent | Compare le câble avec le `DOORn` écrit dans le code |
| Le message `Erreur de lecture du DHT !` s'affiche | Le câble du capteur est mal branché, ou les mesures sont faites trop souvent | Vérifie le câble et attends au moins 2 secondes entre deux mesures |

***

## Étape suivante

Pour découvrir les autres modules, va à la section [Utiliser les modules](led.md). Pour voir quel module se branche sur quel port, regarde la page [Plan de la carte](../basics/board-map.md).

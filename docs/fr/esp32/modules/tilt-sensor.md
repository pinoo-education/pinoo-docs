---
icon: material/angle-acute
---

# Qu'est-ce que le capteur d'inclinaison et de choc ? Comment l'utiliser ?

Le capteur d'inclinaison et de choc (Tilt & Vibration Sensor) est un module d'entrée numérique. Grâce aux petites billes de métal qu'il contient, il détecte quand son angle change ou quand il est secoué ou reçoit un choc. On l'utilise souvent dans des projets de détecteur de tremblement de terre, des alarmes antivol ou pour savoir si un jouet est tombé.

!!! info "Info"

    **Ports où tu peux le brancher :** ports 1, 2, 3, 4, 5, 6, 7, 8, 9 (entrée numérique). Tu peux voir le plan des ports sur la page [Plan de la carte Pinoo ESP32](../basics/board-map.md).

![Capteur d'inclinaison et de choc, mis en évidence dans le tableau des modules Pinoo](../assets/modul-egim-darbe-sensoru.jpg)

***

## 1. Branchement et broches

Ce module doit être branché sur un port (door) de la Pinoo ESP32 qui a les bonnes caractéristiques.

| Modèle de carte | Ports utilisables (Doors) |
| --- | --- |
| **Pinoo ESP32** | Ports 1, 2, 3, 4, 5, 6, 7, 8, 9 |

!!! warning "Attention"

    Le port 10 est la ligne I2C : ce module ne s'y branche pas.

### Schéma de branchement

```mermaid
graph LR
    PinooCard["Carte Pinoo ESP32"] -->|"Port numérique (1-4 ou 6-8)"| RJ11_Kablo["Câble de connexion RJ11"]
    RJ11_Kablo --> Modul["Capteur d'inclinaison et de choc"]
```

***

## 2. Utilisation avec le Pinoo SDK (Arduino C++)

Le code ci-dessous est un exemple pour ce module, préparé avec le **Pinoo SDK**. Dans l'exemple, le module est branché sur le **port 2**. Tu peux aussi l'ouvrir dans l'Arduino IDE avec **Fichier > Exemples > Pinoo Modules > Pinoo\_ESP32 > Tilt** (**File > Examples > Pinoo Modules > Pinoo\_ESP32 > Tilt**).

```cpp
/**
 * @file Tilt.ino
 * @brief Pinoo ESP32 Shield — Eğim ve Darbe Sensörü kullanım örneği.
 *
 * Bu örnek Port 2'ye bağlı Eğim ve Darbe (Tilt) sensöründen eğim veya
 * darbe durumunu dijital olarak okumayı gösterir.
 *
 * Bilingual (TR/EN) Tilt & Vibration Sensor example for Pinoo ESP32 Shield.
 */

#include <Pinoo.h>

#if !defined(ARDUINO_ARCH_ESP32)
  #error "Cet exemple est uniquement pour le Pinoo ESP32 Shield. / This example is only for Pinoo ESP32 Shield."
#endif

// Capteur d'inclinaison/choc sur le port 2 / Tilt sensor on Port 2 (D17)
Pinoo_Tilt tilt(DOOR2);

void setup() {
  Serial.begin(115200);
  tilt.begin(); // Démarrer le capteur / Initialize sensor
}

void loop() {
  // Le capteur est-il penché ou a-t-il reçu un choc ? / Check tilt state
  bool egimVar = tilt.isTilted();

  Serial.print("État du capteur / Sensor State: ");
  if (egimVar) {
    Serial.println("INCLINE / CHOC (TILTED / SHOCK)");
  } else {
    Serial.println("EQUILIBRE (BALANCED / NORMAL)");
  }

  delay(100);
}
```

### Que vas-tu voir ?

Dans le Moniteur série (115200 bauds), quand tu penches ou secoues le capteur, il affiche `INCLINE / CHOC (TILTED / SHOCK)`, et quand il ne bouge pas, `EQUILIBRE (BALANCED / NORMAL)`.

***

## 3. Fonctions utilisées

| Fonction | Que fait-elle ? |
| --- | --- |
| `begin()` | Prépare la broche du capteur. |
| `isTilted()` | Renvoie `true` si le capteur est penché ou secoué. |
| `readValue()` | Donne la valeur brute du capteur. |

***

## 4. Erreurs fréquentes

| Symptôme | Cause possible | Solution |
| --- | --- | --- |
| Erreur de compilation `E13` | Le module a été déclaré sur le port I2C (port 10) | Utilise un port entre `DOOR1` et `DOOR9` |
| Le module ne fonctionne pas | Le câble est branché sur le mauvais port, ou le port du code est différent | Compare le câble avec `DOORn` dans le code |

***

## Étape suivante

Pour découvrir d'autres modules, va à la section [Utiliser les modules](led.md). Pour voir quel module se branche sur quel port, regarde la page [Plan de la carte](../basics/board-map.md).

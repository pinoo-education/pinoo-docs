---
icon: material/angle-acute
---

# Qu'est-ce que le capteur d'inclinaison et de choc ? Comment l'utiliser ?

Le capteur d'inclinaison et de choc (Tilt & Vibration Sensor) est un module d'entrée numérique. Grâce aux petites billes de métal qu'il contient, il détecte quand son angle change ou quand il reçoit une secousse ou un choc. On l'utilise souvent dans les projets de détecteur de tremblement de terre, dans les alarmes antivol ou pour savoir si un jouet s'est renversé.

!!! info "Info"

    **Ports où tu peux le brancher :** port 1, port 2 (numériques). Tu peux voir la carte des ports sur la page [Schéma de la carte Pinoo Moto](../basics/board-map.md).

![Le capteur d'inclinaison et de choc mis en évidence dans le tableau des modules Pinoo](../assets/moto-modul-egim-darbe-sensoru.jpg)

***

## 1. Branchement et broches

Ce module doit être branché sur un port (door) de la Pinoo Moto qui a les bonnes caractéristiques.

| Modèle de carte | Ports utilisables (Doors) |
| --------------- | ------------------------- |
| **Pinoo Moto**  | Port 1, port 2            |

### Schéma de branchement

```mermaid
graph LR
    PinooCard["Carte Pinoo Moto"] -->|"Port 1 ou port 2 (violet-vert)"| RJ11_Kablo["Câble de connexion RJ11"]
    RJ11_Kablo --> Modul["Capteur d'inclinaison et de choc"]
```

***

## 2. Utilisation avec le Pinoo SDK (Arduino C++)

Le code ci-dessous est un exemple pour ce module, écrit avec le **Pinoo SDK**. Dans l'exemple, le module est branché sur le **port 1**. Tu peux aussi l'ouvrir dans l'Arduino IDE depuis **Fichier > Exemples > Pinoo Modules > Pinoo\_Moto > Tilt** (**File > Examples > Pinoo Modules > Pinoo\_Moto > Tilt**).

```cpp
/**
 * @file Tilt.ino
 * @brief Bilingual (TR/EN) example for Pinoo Tilt/Vibration Sensor module.
 * 
 * Bu örnek Door 1'e bağlı Eğim ve Darbe Sensörünün kullanımını gösterir.
 * This example demonstrates usage of Tilt and Vibration Sensor connected to Door 1.
 */

#include <Pinoo.h>

// Capteur d'inclinaison et de choc branché sur le port 1 (Door 1, numérique)
Pinoo_Tilt tiltSensor(DOOR1);

void setup() {
  Serial.begin(9600);
  tiltSensor.begin(); // Préparer le capteur
}

void loop() {
  // Vérifier si une inclinaison ou un choc est détecté
  bool tilted = tiltSensor.isTilted();

  Serial.print("État du capteur : ");
  if (tilted) {
    Serial.println("INCLINAISON-CHOC DÉTECTÉ");
  } else {
    Serial.println("NORMAL");
  }

  delay(100);
}
```

### Que vas-tu voir ?

Dans le Moniteur série (**Serial Monitor**), tu verras `INCLINAISON-CHOC DÉTECTÉ` quand tu penches ou secoues le capteur, et `NORMAL` quand il ne bouge pas.

***

## 3. Fonctions utilisées

| Fonction      | Que fait-elle ?                                              |
| ------------- | ------------------------------------------------------------ |
| `begin()`     | Prépare la broche du capteur.                                |
| `isTilted()`  | Renvoie `true` si le capteur est penché ou a été secoué.     |
| `readValue()` | Donne la valeur brute du capteur.                            |

***

## 4. Erreurs fréquentes

| Symptôme                     | Cause possible                                                      | Solution                                                  |
| ---------------------------- | ------------------------------------------------------------------- | --------------------------------------------------------- |
| Erreur de compilation `E13`  | Le module a été déclaré sur un port qui n'est pas numérique         | Utilise `DOOR1` ou `DOOR2`                                |
| Le module ne fonctionne pas  | Le câble est dans le mauvais port, ou le code indique un autre port | Compare le câble avec le `DOORn` écrit dans ton code      |

Pour plus de solutions, consulte la page [Dépannage](../troubleshooting.md).

***

## Étape suivante

Pour découvrir les autres modules, va à la section [Utilisation des modules](led.md). Pour voir quel module se branche sur quel port, consulte la page [Schéma de la carte](../basics/board-map.md).

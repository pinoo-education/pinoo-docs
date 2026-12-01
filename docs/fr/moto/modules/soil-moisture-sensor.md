---
icon: material/sprout
---

# Qu'est-ce que le capteur d'humidité du sol ? Comment l'utiliser ?

Le capteur d'humidité du sol (Soil Moisture Sensor) est un capteur d'entrée analogique qui sert à mesurer la quantité d'eau dans la terre (son niveau d'humidité). Les deux pointes du capteur mesurent la résistance de l'eau qui se trouve dans la terre. On l'utilise beaucoup dans les systèmes d'arrosage intelligents, les projets de surveillance d'un pot de fleurs et l'automatisation agricole.

!!! info "Info"

    **Ports où tu peux le brancher :** port 3, port 4 (analogiques). Tu peux voir la carte des ports sur la page [Schéma de la carte Pinoo Moto](../basics/board-map.md).

![Le capteur d'humidité du sol mis en évidence dans le tableau des modules Pinoo](../assets/moto-modul-toprak-nem-sensoru.jpg)

***

## 1. Branchement et broches

Ce module doit être branché sur un port de la Pinoo Moto qui a les bonnes caractéristiques.

| Modèle de carte | Ports utilisables |
| --------------- | ----------------- |
| **Pinoo Moto**  | Port 3, port 4    |

### Schéma de branchement

```mermaid
graph LR
    PinooCard["Carte Pinoo Moto"] -->|"Port 3 (rouge-jaune) ou port 4 (rouge-blanc)"| RJ11_Kablo["Câble de connexion RJ11"]
    RJ11_Kablo --> Modul["Capteur d'humidité du sol"]
```

***

## 2. Utilisation avec le Pinoo SDK (Arduino C++)

Le code ci-dessous est un exemple pour ce module, écrit avec le **Pinoo SDK**. Dans l'exemple, le module est branché sur le **port 3**. Tu peux aussi l'ouvrir dans l'Arduino IDE depuis **Fichier > Exemples > Pinoo Modules > Pinoo\_Moto > SoilMoisture** (**File > Examples > Pinoo Modules > Pinoo\_Moto > SoilMoisture**).

```cpp
/**
 * @file SoilMoisture.ino
 * @brief Exemple pour le module capteur d'humidité du sol Pinoo.
 * 
 * Cet exemple montre comment utiliser le module capteur d'humidité du sol branché sur le port 3 (Door 3).
 */

#include <Pinoo.h>

// Capteur d'humidité du sol branché sur le port 3 (analogique)
Pinoo_SoilMoisture soilSensor(DOOR3);

void setup() {
  Serial.begin(9600);
  soilSensor.begin(); // Préparer le capteur
}

void loop() {
  // Lire le niveau d'humidité du sol (valeur brute et pourcentage)
  int raw = soilSensor.readValue();
  int percent = soilSensor.getMoisturePercentage();

  // Afficher les valeurs dans le Moniteur série
  Serial.print("Humidité : ");
  Serial.print(raw);
  Serial.print(" (");
  Serial.print(percent);
  Serial.println("%)");

  delay(500);
}
```

### Que vas-tu voir ?

Dans le Moniteur série (**Serial Monitor**), tu lis toutes les demi-secondes `Humidité : valeur brute (pourcentage%)`. Quand tu plantes les pointes dans de la terre mouillée, la valeur change.

***

## 3. Fonctions utilisées

| Fonction                  | Que fait-elle ?                            |
| ------------------------- | ------------------------------------------ |
| `begin()`                 | Prépare la broche du capteur.              |
| `readValue()`             | Donne la valeur analogique brute.          |
| `getMoisturePercentage()` | Donne l'humidité en pourcentage (%).       |

***

## 4. Erreurs fréquentes

| Symptôme                    | Cause possible                                                      | Solution                                             |
| --------------------------- | ------------------------------------------------------------------- | ---------------------------------------------------- |
| Erreur de compilation `E01` | Le module a été déclaré sur un port qui n'est pas analogique        | Utilise `DOOR3` ou `DOOR4`                           |
| Le module ne fonctionne pas | Le câble est dans le mauvais port, ou le code indique un autre port | Compare le câble avec le `DOORn` écrit dans ton code |

Pour plus de solutions, consulte la page [Dépannage](../troubleshooting.md).

***

## Étape suivante

Pour découvrir les autres modules, va à la section [Utilisation des modules](led.md). Pour voir quel module se branche sur quel port, consulte la page [Schéma de la carte](../basics/board-map.md).

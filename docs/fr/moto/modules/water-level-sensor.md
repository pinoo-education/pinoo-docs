---
icon: material/water
---

# Qu'est-ce que le capteur de niveau d'eau ? Comment l'utiliser ?

Le capteur de niveau d'eau (Water Level Sensor) est un capteur d'entrée analogique. Grâce aux pistes de cuivre parallèles qu'il porte, il mesure le changement de résistance qui se produit quand il touche l'eau. On l'utilise pour connaître la hauteur de l'eau dans les projets d'alarme de pluie, pour surveiller le remplissage d'un réservoir ou dans les systèmes d'arrosage pour l'agriculture intelligente.

!!! info "Info"

    **Ports où tu peux le brancher :** port 3, port 4 (analogiques). Tu peux voir la carte des ports sur la page [Schéma de la carte Pinoo Moto](../basics/board-map.md).

![Le capteur de niveau d'eau mis en évidence dans le tableau des modules Pinoo](../assets/moto-modul-su-seviye-sensoru.jpg)

***

## 1. Branchement et broches

Ce module doit être branché sur un port (door) de la Pinoo Moto qui a les bonnes caractéristiques.

| Modèle de carte | Ports utilisables (Doors) |
| --------------- | ------------------------- |
| **Pinoo Moto**  | Port 3, port 4            |

!!! warning "Attention"

    Ne plonge pas la partie électronique du capteur dans l'eau. Seule la partie du bas, avec les pistes de cuivre, doit toucher l'eau.

### Schéma de branchement

```mermaid
graph LR
    PinooCard["Carte Pinoo Moto"] -->|"Port 3 (rouge-jaune) ou port 4 (rouge-blanc)"| RJ11_Kablo["Câble de connexion RJ11"]
    RJ11_Kablo --> Modul["Capteur de niveau d'eau"]
```

***

## 2. Utilisation avec le Pinoo SDK (Arduino C++)

Le code ci-dessous est un exemple pour ce module, écrit avec le **Pinoo SDK**. Dans l'exemple, le module est branché sur le **port 3**. Tu peux aussi l'ouvrir dans l'Arduino IDE depuis **Fichier > Exemples > Pinoo Modules > Pinoo\_Moto > WaterSensor** (**File > Examples > Pinoo Modules > Pinoo\_Moto > WaterSensor**).

```cpp
/**
 * @file WaterSensor.ino
 * @brief Bilingual (TR/EN) example for Pinoo Water Sensor module.
 * 
 * Bu örnek Door 3'e bağlı Su Seviyesi Sensörü modülünün kullanımını gösterir.
 * This example demonstrates usage of Water Level Sensor module connected to Door 3.
 */

#include <Pinoo.h>

// Capteur de niveau d'eau branché sur le port 3 (Door 3, analogique)
Pinoo_WaterSensor waterSensor(DOOR3);

void setup() {
  Serial.begin(9600);
  waterSensor.begin(); // Préparer le capteur
}

void loop() {
  // Lire la valeur analogique brute du niveau d'eau
  int level = waterSensor.readValue();

  // Afficher la valeur dans le Moniteur série
  Serial.print("Niveau d'eau : ");
  Serial.println(level);

  delay(200);
}
```

### Que vas-tu voir ?

Dans le Moniteur série (**Serial Monitor**), tu verras `Niveau d'eau : valeur`. Plus tu plonges le capteur dans l'eau, plus la valeur change.

***

## 3. Fonctions utilisées

| Fonction      | Que fait-elle ?                                                                                   |
| ------------- | ------------------------------------------------------------------------------------------------- |
| `begin()`     | Prépare la broche du capteur.                                                                     |
| `readValue()` | Donne la valeur analogique brute. La valeur change quand la partie plongée dans l'eau s'agrandit. |

***

## 4. Erreurs fréquentes

| Symptôme                     | Cause possible                                                      | Solution                                                  |
| ---------------------------- | ------------------------------------------------------------------- | --------------------------------------------------------- |
| Erreur de compilation `E01`  | Le module a été déclaré sur un port qui n'est pas analogique        | Utilise `DOOR3` ou `DOOR4`                                |
| Le module ne fonctionne pas  | Le câble est dans le mauvais port, ou le code indique un autre port | Compare le câble avec le `DOORn` écrit dans ton code      |

Pour plus de solutions, consulte la page [Dépannage](../troubleshooting.md).

***

## Étape suivante

Pour découvrir les autres modules, va à la section [Utilisation des modules](led.md). Pour voir quel module se branche sur quel port, consulte la page [Schéma de la carte](../basics/board-map.md).

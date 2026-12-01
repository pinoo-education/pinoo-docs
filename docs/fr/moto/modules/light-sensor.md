---
icon: material/brightness-6
---

# Qu'est-ce que le capteur de lumière ? Comment l'utiliser ?

Le capteur de lumière (LDR, de l'anglais Light Dependent Resistor : résistance qui dépend de la lumière) est un capteur d'entrée analogique. Sa résistance change selon la quantité de lumière qu'il reçoit (sa valeur en lux) : il peut ainsi savoir si l'endroit est éclairé ou sombre. On l'utilise souvent dans des projets de lampadaire intelligent, des circuits qui détectent le jour et la nuit, ou des panneaux solaires qui suivent la lumière.

!!! info "Info"

    **Ports où tu peux le brancher :** port 3, port 4 (analogiques). Tu peux voir la carte des ports sur la page [Schéma de la carte Pinoo Moto](../basics/board-map.md).

![Le capteur de lumière (LDR) mis en évidence dans le tableau des modules Pinoo](../assets/moto-modul-isik-siddeti-sensoru.jpg)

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
    RJ11_Kablo --> Modul["Capteur de lumière (LDR)"]
```

***

## 2. Utilisation avec le Pinoo SDK (Arduino C++)

Le code ci-dessous est un exemple pour ce module, écrit avec le **Pinoo SDK**. Dans l'exemple, le module est branché sur le **port 3**. Tu peux aussi l'ouvrir dans l'Arduino IDE depuis **Fichier > Exemples > Pinoo Modules > Pinoo\_Moto > Ldr** (**File > Examples > Pinoo Modules > Pinoo\_Moto > Ldr**).

```cpp
/**
 * @file Ldr.ino
 * @brief Exemple pour le module capteur de lumière (LDR) Pinoo.
 * 
 * Cet exemple montre comment utiliser le module capteur de lumière (LDR) branché sur le port 3 (Door 3).
 */

#include <Pinoo.h>

// Capteur de lumière branché sur le port 3 (analogique)
Pinoo_Ldr ldr(DOOR3);

void setup() {
  Serial.begin(9600);
  ldr.begin(); // Préparer le LDR
}

void loop() {
  // Lire le niveau de lumière (valeur brute et pourcentage)
  int raw = ldr.readValue();
  int percent = ldr.getLightPercentage();

  // Afficher les valeurs dans le Moniteur série
  Serial.print("Lumière : ");
  Serial.print(raw);
  Serial.print(" (");
  Serial.print(percent);
  Serial.println("%)");

  delay(500);
}
```

### Que vas-tu voir ?

Dans le Moniteur série (**Serial Monitor**), tu lis toutes les demi-secondes `Lumière : valeur brute (pourcentage%)`. Quand tu couvres le capteur avec ta main, la valeur change.

***

## 3. Fonctions utilisées

| Fonction               | Que fait-elle ?                                   |
| ---------------------- | ------------------------------------------------- |
| `begin()`              | Prépare la broche du capteur.                     |
| `readValue()`          | Donne la valeur analogique brute.                 |
| `getLightPercentage()` | Donne le niveau de lumière en pourcentage (%).    |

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

---
icon: material/knob
---

# Qu'est-ce qu'un potentiomètre ? Comment l'utiliser ?

Le module potentiomètre est une résistance réglable : quand tu tournes son bouton avec la main, sa valeur de résistance change. Il fonctionne en changeant la tension qui arrive à la carte, et c'est un élément d'entrée analogique. On l'utilise beaucoup comme commande pour les articulations des bras robots, pour baisser ou monter le son ou la luminosité comme sur une radio, et dans différents jeux.

!!! info "Info"

    **Ports où tu peux le brancher :** port 3, port 4 (analogiques). Tu peux voir la carte des ports sur la page [Schéma de la carte Pinoo Moto](../basics/board-map.md).

![Le potentiomètre mis en évidence dans le tableau des modules Pinoo](../assets/moto-modul-potansiyometre.jpg)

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
    RJ11_Kablo --> Modul["Module potentiomètre"]
```

***

## 2. Utilisation avec le Pinoo SDK (Arduino C++)

Le code ci-dessous est un exemple pour ce module, écrit avec le **Pinoo SDK**. Dans l'exemple, le module est branché sur le **port 3**. Tu peux aussi l'ouvrir dans l'Arduino IDE depuis **Fichier > Exemples > Pinoo Modules > Pinoo\_Moto > Potentiometer** (**File > Examples > Pinoo Modules > Pinoo\_Moto > Potentiometer**).

```cpp
/**
 * @file Potentiometer.ino
 * @brief Exemple pour le module potentiomètre Pinoo.
 * 
 * Cet exemple montre comment utiliser le module potentiomètre branché sur le port 3 (Door 3).
 */

#include <Pinoo.h>

// Potentiomètre branché sur le port 3 (analogique)
Pinoo_Potentiometer pot(DOOR3);

void setup() {
  Serial.begin(9600);
  pot.begin(); // Préparer le potentiomètre
}

void loop() {
  // Lire la valeur brute et la position en pourcentage
  int raw = pot.readValue();
  int percent = pot.getValuePercentage();

  Serial.print("Potentiomètre : ");
  Serial.print(raw);
  Serial.print(" (");
  Serial.print(percent);
  Serial.println("%)");

  delay(200);
}
```

### Que vas-tu voir ?

Dans le Moniteur série (**Serial Monitor**), tu lis `Potentiomètre : valeur brute (pourcentage%)`. Quand tu tournes le bouton, la valeur change.

***

## 3. Fonctions utilisées

| Fonction               | Que fait-elle ?                                    |
| ---------------------- | -------------------------------------------------- |
| `begin()`              | Prépare la broche du potentiomètre.                |
| `readValue()`          | Donne la valeur analogique brute.                  |
| `getValuePercentage()` | Donne la position du bouton en pourcentage (%).    |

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

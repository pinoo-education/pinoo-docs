---
icon: material/ruler
---

# Qu'est-ce que le capteur de distance à ultrasons ? Comment l'utiliser ?

Le capteur de distance à ultrasons (HC-SR04) envoie un son très aigu que l'oreille humaine ne peut pas entendre, puis il mesure le temps que met ce son pour rebondir sur un objet et revenir. Avec ce temps, il calcule la distance jusqu'à l'objet en centimètres. On l'utilise dans des robots qui évitent les obstacles, et dans des projets comme un capteur de stationnement ou la mesure d'un niveau.

!!! info "Info"

    **Ports où tu peux le brancher :** port 1, port 2 (numériques, deux signaux). Tu peux voir la carte des ports sur la page [Schéma de la carte Pinoo Moto](../basics/board-map.md).

![Le capteur de distance à ultrasons mis en évidence dans le tableau des modules Pinoo](../assets/moto-modul-ultrasonik-mesafe-sensoru.jpg)

***

## 1. Branchement et broches

Ce module doit être branché sur un port de la Pinoo Moto qui a les bonnes caractéristiques.

| Modèle de carte | Ports utilisables |
| --------------- | ----------------- |
| **Pinoo Moto**  | Port 1, port 2    |

!!! warning "Attention"

    Le capteur à ultrasons utilise deux broches numériques : **TRIG** (envoie le son, broche pin2 du port) et **ECHO** (écoute l'écho, broche pin4 du port). C'est pour cela qu'il se branche seulement sur le **port 1** ou le **port 2**. Le port 3 est seulement analogique, et le port 4 est la ligne I2C. Quand il est branché sur le port 1, la LED de la carte clignote très vite : c'est normal, car la broche TRIG (D13) est la même que celle de la LED intégrée.

### Schéma de branchement

```mermaid
graph LR
    PinooCard["Carte Pinoo Moto"] -->|"Port 1 ou port 2 (violet-vert)"| RJ11_Kablo["Câble de connexion RJ11"]
    RJ11_Kablo --> Modul["Capteur de distance à ultrasons"]
```

***

## 2. Utilisation avec le Pinoo SDK (Arduino C++)

Le code ci-dessous est un exemple pour ce module, écrit avec le **Pinoo SDK**. Dans l'exemple, le module est branché sur le **port 1**. Tu peux aussi l'ouvrir dans l'Arduino IDE depuis **Fichier > Exemples > Pinoo Modules > Pinoo\_Moto > DistanceSensor** (**File > Examples > Pinoo Modules > Pinoo\_Moto > DistanceSensor**).

```cpp
/**
 * @file DistanceSensor.ino
 * @brief Exemple pour le module capteur de distance Pinoo.
 * 
 * Cet exemple montre comment utiliser le capteur de distance HC-SR04 branché sur le port 1 (Door 1).
 */

#include <Pinoo.h>

// Capteur de distance branché sur le port 1 (deux signaux)
Pinoo_DistanceSensor distanceSensor(DOOR1);

void setup() {
  Serial.begin(9600);
  distanceSensor.begin(); // Préparer le capteur
}

void loop() {
  // Mesurer la distance en centimètres
  float distance = distanceSensor.getDistance();

  // Afficher la valeur dans le Moniteur série
  Serial.print("Distance : ");
  if (distance >= 0) {
    Serial.print(distance);
    Serial.println(" cm");
  } else {
    Serial.println("Hors de portée");
  }

  delay(200);
}
```

### Que vas-tu voir ?

Dans le Moniteur série (**Serial Monitor**), tu lis `Distance : .. cm`. Plus tu approches ta main du capteur, plus la valeur diminue. Si aucun objet n'est détecté, il affiche `Hors de portée`.

***

## 3. Fonctions utilisées

| Fonction        | Que fait-elle ?                                                                                              |
| --------------- | ------------------------------------------------------------------------------------------------------------ |
| `begin()`       | Prépare les broches du capteur.                                                                              |
| `getDistance()` | Donne la distance en centimètres (cm). S'il n'y a pas d'écho (objet trop loin ou absent), elle renvoie `-1`. |

***

## 4. Erreurs fréquentes

| Symptôme                    | Cause possible                                                      | Solution                                             |
| --------------------------- | ------------------------------------------------------------------- | ---------------------------------------------------- |
| Erreur de compilation `E02` | Le module a besoin d'un port numérique à deux signaux               | Utilise `DOOR1` ou `DOOR2`                           |
| Le module ne fonctionne pas | Le câble est dans le mauvais port, ou le code indique un autre port | Compare le câble avec le `DOORn` écrit dans ton code |

Pour plus de solutions, consulte la page [Dépannage](../troubleshooting.md).

***

## Étape suivante

Pour découvrir les autres modules, va à la section [Utilisation des modules](led.md). Pour voir quel module se branche sur quel port, consulte la page [Schéma de la carte](../basics/board-map.md).

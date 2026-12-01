---
icon: material/gamepad-variant
---

# Qu'est-ce qu'un joystick ? Comment l'utiliser ?

Le module joystick est un module d'entrée analogique qu'on utilise souvent pour contrôler un mouvement en deux dimensions (sur les axes X et Y). Il contient deux potentiomètres qui mesurent les mouvements dans les directions X et Y. On l'utilise pour diriger des robots, orienter des caméras ou jouer à des jeux simples sur un écran.

!!! info "Info"

    **Ports où tu peux le brancher :** port 3, port 4 (analogiques). Tu peux voir la carte des ports sur la page [Schéma de la carte Pinoo Moto](../basics/board-map.md).

![Le joystick mis en évidence dans le tableau des modules Pinoo](../assets/moto-modul-joystick.jpg)

***

## 1. Branchement et broches

Ce module doit être branché sur un port de la Pinoo Moto qui a les bonnes caractéristiques.

| Modèle de carte | Ports utilisables |
| --------------- | ----------------- |
| **Pinoo Moto**  | Port 3, port 4    |

!!! warning "Attention"

    Le joystick utilise deux broches analogiques (l'axe X sur la broche pin4 du port, l'axe Y sur la broche pin2). C'est pour cela qu'il se branche seulement sur le **port 3** ou le **port 4**.

### Schéma de branchement

```mermaid
graph LR
    PinooCard["Carte Pinoo Moto"] -->|"Port 3 (rouge-jaune) ou port 4 (rouge-blanc)"| RJ11_Kablo["Câble de connexion RJ11"]
    RJ11_Kablo --> Modul["Module joystick"]
```

***

## 2. Utilisation avec le Pinoo SDK (Arduino C++)

Le code ci-dessous est un exemple pour ce module, écrit avec le **Pinoo SDK**. Dans l'exemple, le module est branché sur le **port 3**. Tu peux aussi l'ouvrir dans l'Arduino IDE depuis **Fichier > Exemples > Pinoo Modules > Pinoo\_Moto > Joystick** (**File > Examples > Pinoo Modules > Pinoo\_Moto > Joystick**).

```cpp
/**
 * @file Joystick.ino
 * @brief Exemple pour le module joystick Pinoo.
 * 
 * Cet exemple montre comment utiliser le module joystick branché sur le port 3 (Door 3).
 */

#include <Pinoo.h>

// Joystick branché sur le port 3 (double analogique)
Pinoo_Joystick joystick(DOOR3);

void setup() {
  Serial.begin(9600);
  joystick.begin(); // Préparer le joystick
}

void loop() {
  // Lire les valeurs des axes X et Y
  int xVal = joystick.getX();
  int yVal = joystick.getY();

  // Afficher les valeurs dans le Moniteur série
  Serial.print("Joystick X : ");
  Serial.print(xVal);
  Serial.print(" | Y : ");
  Serial.println(yVal);

  delay(200);
}
```

### Que vas-tu voir ?

Dans le Moniteur série (**Serial Monitor**), tu lis `Joystick X : .. | Y : ..`. Quand tu bouges le manche, les valeurs changent.

***

## 3. Fonctions utilisées

| Fonction            | Que fait-elle ?                                                |
| ------------------- | -------------------------------------------------------------- |
| `begin()`           | Prépare les broches du joystick.                               |
| `getX() / getY()`   | Donne la position sur l'axe X et sur l'axe Y.                  |
| `isButtonPressed()` | Renvoie `true` si le bouton au centre du joystick est enfoncé. |

***

## 4. Erreurs fréquentes

| Symptôme                    | Cause possible                                                      | Solution                                             |
| --------------------------- | ------------------------------------------------------------------- | ---------------------------------------------------- |
| Erreur de compilation `E04` | Le joystick a besoin d'un port avec deux entrées analogiques        | Utilise `DOOR3` ou `DOOR4`                           |
| Le module ne fonctionne pas | Le câble est dans le mauvais port, ou le code indique un autre port | Compare le câble avec le `DOORn` écrit dans ton code |

Pour plus de solutions, consulte la page [Dépannage](../troubleshooting.md).

***

## Étape suivante

Pour découvrir les autres modules, va à la section [Utilisation des modules](led.md). Pour voir quel module se branche sur quel port, consulte la page [Schéma de la carte](../basics/board-map.md).

---
icon: material/gesture-tap-button
---

# Qu'est-ce que le module bouton ? Comment l'utiliser ?

Le module bouton est l'élément d'entrée numérique mécanique le plus simple. Il permet à l'utilisateur de donner une information au système avec la main. Quand tu appuies sur la touche, il ferme le circuit et envoie un signal logique à la carte. On l'utilise souvent comme déclencheur dans les projets de maison intelligente, comme manette dans les jeux, ou pour démarrer et arrêter des appareils.

!!! info "Info"

    **Ports où tu peux le brancher :** port 1, port 2 (numériques). Tu peux voir la carte des ports sur la page [Schéma de la carte Pinoo Moto](../basics/board-map.md).

![Le module bouton mis en évidence dans le tableau des modules Pinoo](../assets/moto-modul-buton-modulu.jpg)

***

## 1. Branchement et broches

Ce module doit être branché sur un port de la Pinoo Moto qui a les bonnes caractéristiques.

| Modèle de carte | Ports utilisables |
| --------------- | ----------------- |
| **Pinoo Moto**  | Port 1, port 2    |

### Schéma de branchement

```mermaid
graph LR
    PinooCard["Carte Pinoo Moto"] -->|"Port 1 ou port 2 (violet-vert)"| RJ11_Kablo["Câble de connexion RJ11"]
    RJ11_Kablo --> Modul["Module bouton"]
```

***

## 2. Utilisation avec le Pinoo SDK (Arduino C++)

Le code ci-dessous est un exemple pour ce module, écrit avec le **Pinoo SDK**. Dans l'exemple, le module est branché sur le **port 1**. Tu peux aussi l'ouvrir dans l'Arduino IDE depuis **Fichier > Exemples > Pinoo Modules > Pinoo\_Moto > Button** (**File > Examples > Pinoo Modules > Pinoo\_Moto > Button**).

```cpp
/**
 * @file Button.ino
 * @brief Exemple pour le module bouton Pinoo.
 * 
 * Cet exemple montre comment utiliser le module bouton branché sur le port 1 (Door 1).
 * This example demonstrates usage of Button module connected to Door 1.
 */

#include <Pinoo.h>

// Module bouton branché sur le port 1 (numérique)
Pinoo_Button button(DOOR1);

void setup() {
  Serial.begin(9600);
  button.begin(); // Préparer le bouton
}

void loop() {
  // Vérifier si le bouton est enfoncé
  bool pressed = button.isPressed();

  Serial.print("État du bouton : ");
  if (pressed) {
    Serial.println("APPUYÉ");
  } else {
    Serial.println("RELÂCHÉ");
  }

  delay(100);
}
```

### Que vas-tu voir ?

Dans le Moniteur série (**Serial Monitor**, 9600 bauds), tu verras `APPUYÉ` quand tu appuies sur le bouton et `RELÂCHÉ` quand tu le lâches.

***

## 3. Fonctions utilisées

| Fonction      | Que fait-elle ?                                       |
| ------------- | ----------------------------------------------------- |
| `begin()`     | Prépare la broche du bouton.                          |
| `isPressed()` | Renvoie `true` tant que le bouton est enfoncé.        |
| `readValue()` | Donne la valeur brute du bouton (`1` ou `0`).         |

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

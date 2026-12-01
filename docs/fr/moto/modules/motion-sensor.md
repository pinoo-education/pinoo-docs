---
icon: material/motion-sensor
---

# Qu'est-ce que le capteur de mouvement ? Comment l'utiliser ?

Le capteur de mouvement (PIR, capteur infrarouge passif) est un capteur d'entrée numérique. Il détecte les ondes infrarouges (les changements de chaleur) émises par les êtres vivants dans son champ de vision, et il sait ainsi s'il y a du mouvement autour de lui. On l'utilise souvent pour l'éclairage d'une maison intelligente, les portes automatiques ou les projets d'alarme de sécurité.

!!! info "Info"

    **Ports où tu peux le brancher :** port 1, port 2 (numériques). Tu peux voir la carte des ports sur la page [Schéma de la carte Pinoo Moto](../basics/board-map.md).

![Le capteur de mouvement (PIR) mis en évidence dans le tableau des modules Pinoo](../assets/moto-modul-hareket-sensoru.jpg)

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
    RJ11_Kablo --> Modul["Capteur de mouvement (PIR)"]
```

***

## 2. Utilisation avec le Pinoo SDK (Arduino C++)

Le code ci-dessous est un exemple pour ce module, écrit avec le **Pinoo SDK**. Dans l'exemple, le module est branché sur le **port 1**. Tu peux aussi l'ouvrir dans l'Arduino IDE depuis **Fichier > Exemples > Pinoo Modules > Pinoo\_Moto > Pir** (**File > Examples > Pinoo Modules > Pinoo\_Moto > Pir**).

```cpp
/**
 * @file Pir.ino
 * @brief Exemple pour le module capteur de mouvement PIR Pinoo.
 * 
 * Cet exemple montre comment utiliser le capteur de mouvement PIR branché sur le port 1 (Door 1).
 */

#include <Pinoo.h>

// Capteur de mouvement PIR branché sur le port 1 (numérique)
Pinoo_Pir motionSensor(DOOR1);

void setup() {
  Serial.begin(9600);
  motionSensor.begin(); // Préparer le capteur
}

void loop() {
  // Vérifier si un mouvement est détecté
  bool motion = motionSensor.isMotionDetected();

  if (motion) {
    Serial.println("MOUVEMENT DÉTECTÉ");
  } else {
    Serial.println("PAS DE MOUVEMENT");
  }

  delay(250);
}
```

### Que vas-tu voir ?

Dans le Moniteur série (**Serial Monitor**), tu verras `MOUVEMENT DÉTECTÉ` quand un mouvement est détecté, et `PAS DE MOUVEMENT` sinon.

***

## 3. Fonctions utilisées

| Fonction             | Que fait-elle ?                                                          |
| -------------------- | ------------------------------------------------------------------------ |
| `begin()`            | Prépare la broche du capteur.                                            |
| `isMotionDetected()` | Renvoie `true` si un mouvement est détecté.                              |
| `readValue()`        | Donne la valeur brute du capteur (`1` mouvement, `0` pas de mouvement).  |

***

## 4. Erreurs fréquentes

| Symptôme                    | Cause possible                                                      | Solution                                             |
| --------------------------- | ------------------------------------------------------------------- | ---------------------------------------------------- |
| Erreur de compilation `E13` | Le module a été déclaré sur un port qui n'est pas numérique         | Utilise `DOOR1` ou `DOOR2`                           |
| Le module ne fonctionne pas | Le câble est dans le mauvais port, ou le code indique un autre port | Compare le câble avec le `DOORn` écrit dans ton code |

Pour plus de solutions, consulte la page [Dépannage](../troubleshooting.md).

***

## Étape suivante

Pour découvrir les autres modules, va à la section [Utilisation des modules](led.md). Pour voir quel module se branche sur quel port, consulte la page [Schéma de la carte](../basics/board-map.md).

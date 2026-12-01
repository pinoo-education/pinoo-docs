---
icon: material/motion-sensor
---

# Qu'est-ce que le capteur de mouvement ? Comment l'utiliser ?

Le capteur de mouvement (PIR, capteur infrarouge passif) est un capteur d'entrée numérique. Il détecte les ondes infrarouges (les changements de chaleur) émises par les êtres vivants dans son champ de vision, et il sait ainsi s'il y a du mouvement autour de lui. On l'utilise souvent pour l'éclairage d'une maison intelligente, les portes automatiques ou les projets d'alarme de sécurité.

!!! info "Info"

    **Ports où tu peux le brancher :** ports 1, 2, 3, 4, 5, 6, 7, 8, 9 (entrée numérique). Tu peux voir le plan des ports sur la page [Plan de la carte Pinoo ESP32](../basics/board-map.md).

![Capteur de mouvement, mis en évidence dans le tableau des modules Pinoo](../assets/modul-hareket-sensoru.jpg)

***

## 1. Branchement et broches

Ce module doit être branché sur un port de la Pinoo ESP32 qui a les bonnes caractéristiques.

| Modèle de carte | Ports utilisables (Doors) |
| --- | --- |
| **Pinoo ESP32** | Ports 1, 2, 3, 4, 5, 6, 7, 8, 9 |

!!! warning "Attention"

    Le port 10 est la ligne I2C : ce module ne s'y branche pas.

### Schéma de branchement

```mermaid
graph LR
    PinooCard["Carte Pinoo ESP32"] -->|"Port numérique (1-4 ou 6-8)"| RJ11_Kablo["Câble de connexion RJ11"]
    RJ11_Kablo --> Modul["Capteur de mouvement"]
```

***

## 2. Utilisation avec le Pinoo SDK (Arduino C++)

Le code ci-dessous est un exemple pour ce module, écrit avec le **Pinoo SDK**. Dans l'exemple, le module est branché sur le **port 1**. Tu peux aussi l'ouvrir dans l'Arduino IDE par **Fichier > Exemples > Pinoo Modules > Pinoo\_ESP32 > Pir** (**File > Examples > Pinoo Modules > Pinoo\_ESP32 > Pir**).

```cpp
/**
 * @file Pir.ino
 * @brief Pinoo ESP32 Shield — Exemple d'utilisation du capteur de mouvement PIR.
 *
 * Cet exemple montre comment lire le signal numérique du capteur de mouvement PIR
 * branché sur le port 1 pour savoir s'il y a du mouvement autour.
 *
 * Exemple de capteur de mouvement PIR pour Pinoo ESP32 Shield.
 */

#include <Pinoo.h>

#if !defined(ARDUINO_ARCH_ESP32)
  #error "Cet exemple est uniquement pour Pinoo ESP32 Shield."
#endif

// Capteur de mouvement PIR sur le port 1 (D16)
Pinoo_Pir pir(DOOR1);

void setup() {
  Serial.begin(115200);
  pir.begin(); // Préparer le capteur
}

void loop() {
  // Vérifier si un mouvement est détecté
  bool hareketVar = pir.isMotionDetected();

  if (hareketVar) {
    Serial.println("MOUVEMENT DÉTECTÉ !");
  } else {
    Serial.println("Pas de mouvement.");
  }

  delay(250);
}
```

### Que vas-tu voir ?

Dans le Moniteur série (**Serial Monitor**, 115200 bauds), tu lis `MOUVEMENT DÉTECTÉ !` quand un mouvement est détecté, et `Pas de mouvement.` sinon.

***

## 3. Fonctions utilisées

| Fonction | Que fait-elle ? |
| --- | --- |
| `begin()` | Prépare la broche du capteur. |
| `isMotionDetected()` | Renvoie `true` si un mouvement est détecté. |
| `readValue()` | Donne la valeur brute du capteur (`1` s'il y a du mouvement, `0` sinon). |

***

## 4. Erreurs fréquentes

| Problème | Cause possible | Solution |
| --- | --- | --- |
| Erreur de compilation `E13` | Le module a été déclaré sur le port I2C (port 10) | Utilise un port entre `DOOR1` et `DOOR9` |
| Le module ne fonctionne pas | Le câble est branché sur le mauvais port, ou le port dans le code est différent | Compare le câble avec le `DOORn` écrit dans le code |

***

## Étape suivante

Pour découvrir les autres modules, va à la section [Utiliser les modules](led.md). Pour voir quel module se branche sur quel port, regarde la page [Plan de la carte](../basics/board-map.md).

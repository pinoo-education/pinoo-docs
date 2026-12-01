---
icon: material/gamepad-variant
---

# Qu'est-ce qu'un joystick ? Comment l'utiliser ?

Le module joystick est un module d'entrée analogique qui sert généralement à contrôler un mouvement dans deux directions (sur les axes X et Y). À l'intérieur, il y a deux potentiomètres qui mesurent les mouvements dans la direction X et dans la direction Y. On l'utilise dans des projets de robots pour choisir la direction, pour orienter des caméras ou pour jouer à des jeux simples sur un écran.

!!! info "Info"

    **Ports où tu peux le brancher :** ports 6, 7, 8 (double analogique). Tu peux voir le plan des ports sur la page [Plan de la carte Pinoo ESP32](../basics/board-map.md).

![Joystick, mis en évidence dans le tableau des modules Pinoo](../assets/modul-joystick.jpg)

***

## 1. Branchement et broches

Ce module doit être branché sur un port de la Pinoo ESP32 qui a les bonnes caractéristiques.

| Modèle de carte | Ports utilisables (Doors) |
| --- | --- |
| **Pinoo ESP32** | Ports 6, 7, 8 |

!!! warning "Attention"

    Ce module utilise deux signaux analogiques (broches pin4 et pin2 du port). Quand le Wi-Fi est allumé, on ne peut pas faire de lecture analogique sur les **ports 6 et 7** (ADC2). Dans les projets connectés à Internet, utilise le **port 8**.

### Schéma de branchement

```mermaid
graph LR
    PinooCard["Carte Pinoo ESP32"] -->|"Double port analogique (6, 7, 8)"| RJ11_Kablo["Câble de connexion RJ11"]
    RJ11_Kablo --> Modul["Joystick"]
```

***

## 2. Utilisation avec le Pinoo SDK (Arduino C++)

Le code ci-dessous est un exemple pour ce module, écrit avec le **Pinoo SDK**. Dans l'exemple, le module est branché sur le **port 7**. Tu peux aussi l'ouvrir dans l'Arduino IDE par **Fichier > Exemples > Pinoo Modules > Pinoo\_ESP32 > Joystick** (**File > Examples > Pinoo Modules > Pinoo\_ESP32 > Joystick**).

```cpp
/**
 * @file Joystick.ino
 * @brief Pinoo ESP32 Shield — Exemple d'utilisation du module joystick.
 *
 * Cet exemple montre comment lire les valeurs analogiques des axes X et Y
 * du module joystick branché sur le port 7.
 *
 * ATTENTION : le module joystick a besoin de deux lectures analogiques. Le port 7 (D25/D26)
 * permet la lecture analogique (ADC) sur ses deux broches.
 *
 * Exemple de module joystick pour Pinoo ESP32 Shield.
 */

#include <Pinoo.h>

#if !defined(ARDUINO_ARCH_ESP32)
  #error "Cet exemple est uniquement pour Pinoo ESP32 Shield."
#endif

// Joystick sur le port 7 (X = D25, Y = D26)
Pinoo_Joystick joystick(DOOR7);

void setup() {
  Serial.begin(115200);
  joystick.begin(); // Préparer le joystick
}

void loop() {
  // Lire les valeurs des axes X et Y
  // (elles sont mises automatiquement entre 0 et 1023)
  int xVal = joystick.getX();
  int yVal = joystick.getY();

  // Vérifier si le bouton du joystick est enfoncé
  bool butonBasili = joystick.isButtonPressed();

  Serial.print("Axe X : ");
  Serial.print(xVal);
  Serial.print(" | Axe Y : ");
  Serial.print(yVal);
  Serial.print(" | Bouton : ");
  Serial.println(butonBasili ? "ENFONCÉ" : "RELÂCHÉ");

  delay(100);
}
```

### Que vas-tu voir ?

Dans le Moniteur série (**Serial Monitor**, 115200 bauds), tu lis les valeurs des axes X et Y et l'état du bouton. Quand tu bouges le manche, les valeurs changent.

***

## 3. Fonctions utilisées

| Fonction | Que fait-elle ? |
| --- | --- |
| `begin()` | Prépare les broches du joystick. |
| `getX() / getY()` | Donne la position sur l'axe X et sur l'axe Y. |
| `isButtonPressed()` | Renvoie `true` si le bouton au milieu du joystick est enfoncé. |

***

## 4. Erreurs fréquentes

| Problème | Cause possible | Solution |
| --- | --- | --- |
| Erreur de compilation `E04` | Le module a besoin d'un port à deux entrées analogiques | Utilise `DOOR6`, `DOOR7` ou `DOOR8` |
| Le module ne fonctionne pas | Le câble est branché sur le mauvais port, ou le port dans le code est différent | Compare le câble avec le `DOORn` écrit dans le code |

***

## Étape suivante

Pour découvrir les autres modules, va à la section [Utiliser les modules](led.md). Pour voir quel module se branche sur quel port, regarde la page [Plan de la carte](../basics/board-map.md).

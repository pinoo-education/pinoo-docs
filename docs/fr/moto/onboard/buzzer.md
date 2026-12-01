---
icon: material/volume-high
---

# Qu'est-ce que le buzzer intégré ? Comment l'utiliser ?

Avec le buzzer intégré de la Pinoo Moto, tu peux jouer des sons et des mélodies sans rien brancher de plus.

***

## 1. Matériel et broches

Ce composant est directement relié au matériel de la carte Pinoo Moto. Tu n'as donc pas besoin de branchement RJ11 externe.

| Caractéristique              | Description / Emplacement      |
| ---------------------------- | ------------------------------ |
| **Connexion Pinoo Moto**     | Intégré (sur la carte)         |
| **Broche**                   | D8 (`PINOO_INTERNAL_BUZZER`)   |
| **Type**                     | Buzzer passif                  |

Sur le bord droit de la carte, entre **RGB1** et **RGB2**, la pièce noire marquée **BUZZER** est le buzzer intégré :

![Le buzzer intégré mis en évidence sur la carte Pinoo Moto](../assets/moto-kart-dahili-buzzer.jpg)

!!! info "Info"

    Le buzzer intégré est **passif** : il sonne à la fréquence (en Hz) que tu lui donnes, il peut donc jouer une mélodie avec différentes notes. Le [module buzzer](../modules/buzzer.md) qui se branche sur un port, lui, est **actif** et sonne sur une seule note fixe. Quand tu écris `PINOO_INTERNAL_BUZZER` dans le code, le type passif est choisi automatiquement.

### Schéma du flux de données

```mermaid
graph LR
    PinooCard["Pinoo Moto (intégré)"] -->|"Intégré (broche 8)"| Modul["Buzzer intégré"]
```

***

## 2. Utilisation avec le Pinoo SDK (Arduino C++)

Le code ci-dessous est un programme de contrôle qui montre l'utilisation de base de ce composant avec le **Pinoo SDK**.

```cpp
/**
 * @file Internal_Components.ino
 * @brief Bilingual (TR/EN) example for Pinoo Moto on-board components.
 * 
 * Bu örnek Pinoo Moto kartındaki dahili LED (D13), pasif buzzer (D8) ve 
 * RGB LED şeridinin (D9 pinine bağlı NeoPixel zinciri) kullanımını gösterir.
 * 
 * This example shows the usage of on-board components of Pinoo Moto:
 * LED (D13), Passive Buzzer (D8), and RGB LED strip (NeoPixel chain on Pin D9).
 */

#include <Pinoo.h>

// Déclaration des composants intégrés
Pinoo_Led dahiliLed(PINOO_INTERNAL_LED);               // LED intégrée (D13)
Pinoo_Buzzer dahiliBuzzer(PINOO_INTERNAL_BUZZER, PASSIVE_BUZZER); // Buzzer passif intégré (D8)
Pinoo_RgbLed dahiliRgb(PINOO_INTERNAL_RGB, 2);         // LED RVB intégrées (2 sur D9)

void setup() {
  Serial.begin(9600);
  
  // Préparer les composants
  dahiliLed.begin();
  dahiliBuzzer.begin();
  dahiliRgb.begin();

  // Régler la luminosité des LED RVB
  dahiliRgb.setBrightness(50);

  Serial.println("Composants intégrés de la Pinoo Moto prêts");
}

void loop() {
  // Allumer la LED, mettre les LED RVB en rouge et faire sonner le buzzer
  dahiliLed.turnOn();
  dahiliRgb.setColorAll(255, 0, 0); // Rouge
  dahiliBuzzer.playTone(1000);      // Jouer une note à 1000 Hz
  delay(1000);

  // Éteindre la LED et les LED RVB, arrêter le buzzer
  dahiliLed.turnOff();
  dahiliRgb.clear();
  dahiliBuzzer.stop();
  delay(1000);

  // Mettre les LED RVB en vert
  dahiliRgb.setColor(0, 0, 255, 0); // LED 0 en vert
  dahiliRgb.setColor(1, 0, 255, 0); // LED 1 en vert
  delay(1000);
  dahiliRgb.clear();
}
```

***

## 3. Fonctions utilisées

| Fonction                      | Que fait-elle ?                                                                    |
| ----------------------------- | ---------------------------------------------------------------------------------- |
| `begin()`                     | Prépare la broche du buzzer.                                                       |
| `playTone(fréquence)`         | Commence à sonner à la fréquence donnée (en Hz), jusqu'à ce que tu appelles `stop()`. |
| `playTone(fréquence, durée)`  | Sonne à la fréquence donnée pendant la durée donnée (en ms).                       |
| `stop()`                      | Arrête le son.                                                                     |

---
icon: material/palette
---

# Qu'est-ce que la LED RVB ? Comment l'utiliser ?

La Pinoo Moto a **2 LED RVB intégrées** qui te permettent d'utiliser des couleurs et de la lumière sans rien brancher de plus. Tu peux choisir la couleur de chaque LED séparément.

***

## 1. Matériel et broches

Ce composant est directement relié au matériel de la carte Pinoo Moto. Tu n'as donc pas besoin de branchement RJ11 externe.

| Caractéristique              | Description / Emplacement                    |
| ---------------------------- | -------------------------------------------- |
| **Connexion Pinoo Moto**     | Intégré (sur la carte)                       |
| **Broche**                   | D9 (`PINOO_INTERNAL_RGB`)                    |
| **Type**                     | 2 LED RVB (NeoPixel), sur une seule ligne    |

Sur le bord droit de la carte, les deux LED blanches marquées **RGB1** et **RGB2** sont les LED RVB intégrées. Dans le code, la LED 0 correspond à RGB1 et la LED 1 à RGB2 :

![Les LED RVB intégrées mises en évidence sur la carte Pinoo Moto](../assets/moto-kart-dahili-rgb-led.jpg)

### Schéma du flux de données

```mermaid
graph LR
    PinooCard["Pinoo Moto (intégré)"] -->|"Intégré (broche 9)"| Modul["LED RVB intégrée"]
```

***

## 2. Utilisation avec le Pinoo SDK (Arduino C++)

Le code ci-dessous est un programme de contrôle qui montre l'utilisation de base de ce composant avec le **Pinoo SDK**.

```cpp
/**
 * @file RgbLed.ino
 * @brief Pinoo RGB LED (NeoPixel) modülü kullanımı.
 * 
 * Bu örnek Pinoo Moto kartındaki dahili RGB LED'lerin (D9 pinine bağlı 2 adet)
 * ve harici RGB LED modüllerinin nasıl kontrol edileceğini gösterir.
 * 
 * This example demonstrates how to control the on-board RGB LEDs (2 LEDs on Pin D9)
 * and external RGB LED modules on the Pinoo Moto board.
 */

#include <Pinoo.h>

// Préparer les LED RVB intégrées (par défaut : broche D9 et 2 LED)
Pinoo_RgbLed dahiliRgb(PINOO_INTERNAL_RGB, 2);

// Remarque : si tu utilises une bande de LED RVB externe, tu peux indiquer le port et le nombre de LED :
// Pinoo_RgbLed hariciRgb(DOOR1, 4); // Module RVB à 4 LED branché sur le port 1 (Door 1)

void setup() {
  Serial.begin(9600);
  
  // Préparer les LED RVB
  dahiliRgb.begin();
  
  // Régler la luminosité (0 - 255)
  dahiliRgb.setBrightness(50); 
  
  Serial.println("LED RVB Pinoo prêtes");
}

void loop() {
  // Étape 1 : mettre les LED intégrées de couleurs différentes (LED 0 : rouge, LED 1 : vert)
  Serial.println("Rouge et vert");
  dahiliRgb.setColor(0, 255, 0, 0);   // LED 0 en rouge
  dahiliRgb.setColor(1, 0, 255, 0);   // LED 1 en vert
  delay(1000);

  // Étape 2 : changer les couleurs (LED 0 : bleu, LED 1 : jaune)
  Serial.println("Bleu et jaune");
  dahiliRgb.setColor(0, 0, 0, 255);   // LED 0 en bleu
  dahiliRgb.setColor(1, 255, 255, 0); // LED 1 en jaune
  delay(1000);

  // Étape 3 : mettre toutes les LED en cyan en même temps
  Serial.println("Cyan (toutes)");
  dahiliRgb.setColorAll(0, 255, 255); // Toutes les LED en cyan
  delay(1000);

  // Étape 4 : éteindre les LED
  Serial.println("Éteindre");
  dahiliRgb.clear();
  delay(1000);
}
```

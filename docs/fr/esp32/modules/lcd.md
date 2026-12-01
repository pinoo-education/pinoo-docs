---
icon: material/monitor
---

# Qu'est-ce qu'un écran LCD ? Comment l'utiliser ?

Le module écran LCD I2C 1602 est une sortie visuelle que nous utilisons dans nos projets pour afficher des informations sous forme de caractères (valeurs des capteurs, messages d'état, compteurs, etc.). Il a 2 lignes de 16 caractères chacune (16x2).

!!! info "Info"

    **Port où tu peux le brancher :** port 10 (I2C). Tu peux voir le plan des ports sur la page [Plan de la carte Pinoo ESP32](../basics/board-map.md).

![Écran LCD, mis en évidence dans le tableau des modules Pinoo](../assets/modul-lcd-ekran.jpg)

***

## 1. Branchement et broches

Ce module doit être branché sur un port de la Pinoo ESP32 qui a les bonnes caractéristiques.

| Modèle de carte | Ports utilisables (Doors) |
| --- | --- |
| **Pinoo ESP32** | Port 10 |

!!! warning "Attention"

    L'écran LCD utilise la ligne I2C et se branche seulement sur le **port 10**. L'adresse par défaut de l'écran est 0x27. Si l'adresse est différente, écris `Pinoo_Lcd lcd(DOOR10, adres);` (remplace `adres` par l'adresse de ton écran).

### Schéma de branchement

```mermaid
graph LR
    PinooCard["Carte Pinoo ESP32"] -->|"Port 10 (I2C)"| RJ11_Kablo["Câble de connexion RJ11"]
    RJ11_Kablo --> Modul["Écran LCD"]
```

***

## 2. Utilisation avec le Pinoo SDK (Arduino C++)

Le code ci-dessous est un exemple pour ce module, écrit avec le **Pinoo SDK**. Dans l'exemple, le module est branché sur le **port 10**. Tu peux aussi l'ouvrir dans l'Arduino IDE par **Fichier > Exemples > Pinoo Modules > Pinoo\_ESP32 > Lcd** (**File > Examples > Pinoo Modules > Pinoo\_ESP32 > Lcd**).

```cpp
/**
 * @file Lcd.ino
 * @brief Pinoo ESP32 Shield — Exemple d'utilisation de l'écran LCD I2C.
 *
 * Cet exemple montre comment utiliser un écran LCD I2C branché sur le
 * port 10 (le port I2C matériel).
 *
 * Broches I2C :
 *   SDA → D21
 *   SCL → D22
 *
 * Exemple d'écran LCD I2C pour Pinoo ESP32 Shield.
 */

#include <Pinoo.h>

#if !defined(ARDUINO_ARCH_ESP32)
  #error "Cet exemple est uniquement pour Pinoo ESP32 Shield."
#endif

// Écran LCD I2C sur le port 10 (l'adresse I2C est souvent 0x27 ou 0x3F)
Pinoo_Lcd lcd(DOOR10);

void setup() {
  lcd.begin(); // Préparer l'écran LCD
  
  lcd.print("Pinoo ESP32!"); // Écrire sur la première ligne
  lcd.setCursor(0, 1);
  lcd.print("LCD I2C pret"); // Écrire sur la deuxième ligne
  delay(2000);
}

void loop() {
  // On se place sur la deuxième ligne et on affiche un compteur de secondes
  lcd.setCursor(0, 1);
  lcd.print("                ");  // Effacer la 2e ligne
  lcd.setCursor(0, 1);
  lcd.print("Secondes: ");
  lcd.print(millis() / 1000);
  delay(500);
}
```

### Que vas-tu voir ?

La première ligne de l'écran affiche `Pinoo ESP32!` et la deuxième ligne `LCD I2C pret`. Deux secondes plus tard, la deuxième ligne commence à compter les secondes passées depuis que la carte s'est allumée.

***

## 3. Fonctions utilisées

| Fonction | Que fait-elle ? |
| --- | --- |
| `begin()` | Prépare l'écran. |
| `backlight() / noBacklight()` | Allume / éteint la lumière de fond. |
| `clear()` | Efface l'écran. |
| `home()` | Ramène le curseur dans le coin en haut à gauche. |
| `setCursor(colonne, ligne)` | Déplace le curseur à la position choisie (colonne 0-15, ligne 0-1). |
| `print(texte) / print(nombre)` | Écrit un texte ou un nombre sur l'écran. |

***

## 4. Erreurs fréquentes

| Problème | Cause possible | Solution |
| --- | --- | --- |
| Erreur de compilation `E03` | L'écran LCD n'a pas été déclaré sur le port I2C | Utilise `DOOR10` |
| Le module ne fonctionne pas | Le câble est branché sur le mauvais port, ou le port dans le code est différent | Compare le câble avec le `DOORn` écrit dans le code |
| L'écran est vide ou n'affiche que des petits carrés | La lumière de fond est éteinte ou l'adresse I2C est différente | Ajoute `lcd.backlight();` dans `setup()`. Si l'adresse n'est pas 0x27, écris `Pinoo_Lcd lcd(DOOR10, adres)` |

***

## Étape suivante

Pour découvrir les autres modules, va à la section [Utiliser les modules](led.md). Pour voir quel module se branche sur quel port, regarde la page [Plan de la carte](../basics/board-map.md).

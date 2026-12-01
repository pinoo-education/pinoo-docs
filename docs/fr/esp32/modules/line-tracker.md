---
icon: material/vector-polyline
---

# Qu'est-ce que le capteur de suivi de ligne ? Comment l'utiliser ?

Le capteur de suivi de ligne est un module d'entrée qui détecte s'il y a une ligne noire sur le sol. Il a deux capteurs : un à gauche et un à droite. Grâce à ces deux capteurs, tu peux savoir si le robot est à droite de la ligne, à gauche, ou juste dessus. C'est avec ce module qu'on fabrique les voitures robots qui suivent une ligne.

!!! info "Info"

    **Ports où tu peux le brancher :** ports 6, 7, 8 (double analogique). Tu peux voir le plan des ports sur la page [Plan de la carte Pinoo ESP32](../basics/board-map.md).

![Capteur de suivi de ligne, mis en évidence dans le tableau des modules Pinoo](../assets/modul-cizgi-izleme-sensoru.jpg)

***

## 1. Comment ça marche ?
Chaque capteur envoie une lumière infrarouge vers le sol et mesure la lumière qui revient. Un sol blanc renvoie beaucoup de lumière, une ligne noire en renvoie peu. Le capteur donne cette différence sous forme d'**un nombre entre 0 et 1023**. Le nombre peut être plus grand sur le blanc ou sur le noir, selon le sol et la hauteur du capteur. C'est pourquoi, la première fois, tu regardes les valeurs et tu choisis un **seuil**. Une valeur au-dessus du seuil compte comme « ligne présente ».

| Capteur gauche | Capteur droit | Ce que ça veut dire |
| --- | --- | --- |
| Ligne présente | Ligne présente | Le robot est sur la ligne (ou à un croisement) |
| Ligne présente | Pas de ligne | La ligne est à gauche, tu dois tourner à gauche |
| Pas de ligne | Ligne présente | La ligne est à droite, tu dois tourner à droite |
| Pas de ligne | Pas de ligne | La ligne est perdue |

***

## 2. Branchement et broches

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
    RJ11_Kablo --> Modul["Capteur de suivi de ligne"]
```

***

## 3. Utilisation avec le Pinoo SDK (Arduino C++)

Le code ci-dessous est un exemple pour ce module, écrit avec le **Pinoo SDK**. Dans l'exemple, le module est branché sur le **port 8**. Tu peux aussi l'ouvrir dans l'Arduino IDE par **Fichier > Exemples > Pinoo Modules > Pinoo\_ESP32 > LineTracker** (**File > Examples > Pinoo Modules > Pinoo\_ESP32 > LineTracker**).

```cpp
/**
 * @file LineTracker.ino
 * @brief Pinoo ESP32 Shield — Exemple d'utilisation du module de suivi de ligne.
 *
 * Cet exemple montre comment lire les valeurs sol noir/blanc du capteur infrarouge
 * de suivi de ligne (Line Tracker) branché sur le port 8.
 *
 * ATTENTION : le module de suivi de ligne est ANALOGIQUE (les capteurs gauche et droit donnent une valeur de 0 à 1023).
 * Il doit donc être branché sur un port à deux entrées analogiques (le même type de port que le joystick).
 *
 * Exemple de capteur de suivi de ligne pour Pinoo ESP32 Shield.
 */

#include <Pinoo.h>

#if !defined(ARDUINO_ARCH_ESP32)
  #error "Cet exemple est uniquement pour Pinoo ESP32 Shield."
#endif

// Capteur de suivi de ligne sur le port 8 (deux entrées analogiques, ADC1 : fonctionne avec le Wi-Fi)
Pinoo_LineTracker tracker(DOOR8);

void setup() {
  Serial.begin(115200);
  tracker.begin(); // Préparer le capteur
  tracker.setThreshold(512); // Seuil de la ligne (0-1023)
}

void loop() {
  // Lire si les capteurs gauche et droit voient la ligne (noir ou blanc)
  Serial.print("Capteur gauche : ");
  Serial.print(tracker.readLeft());
  Serial.print(tracker.isOnLineLeft() ? " (NOIR)" : " (BLANC)");
  Serial.print(" | Capteur droit : ");
  Serial.print(tracker.readRight());
  Serial.println(tracker.isOnLineRight() ? " (NOIR)" : " (BLANC)");

  delay(200);
}
```

### Que vas-tu voir ?

Ouvre le Moniteur série (**Serial Monitor**) à 115200 bauds. Mets d'abord une feuille de papier blanc sous le capteur, puis un ruban adhésif noir, et regarde les nombres des deux capteurs. Choisis un nombre au milieu entre la valeur du blanc et celle du noir, et écris-le dans `tracker.setThreshold(...)`. Ensuite, les lignes passent de `BLANC` à `NOIR`.

***

## 4. Fonctions utilisées

| Fonction | Que fait-elle ? |
| --- | --- |
| `begin()` | Prépare les broches du capteur. On l'appelle une fois dans `setup()`. |
| `readLeft()` | Donne la valeur analogique du capteur gauche (0–1023). |
| `readRight()` | Donne la valeur analogique du capteur droit (0–1023). |
| `setThreshold(seuil)` | Règle la valeur du seuil pour la ligne (0–1023, 512 par défaut). |
| `isOnLineLeft()` | Renvoie `true` si la valeur de gauche est au-dessus du seuil. |
| `isOnLineRight()` | Renvoie `true` si la valeur de droite est au-dessus du seuil. |

***

## 5. Erreurs fréquentes

| Problème | Cause possible | Solution |
| --- | --- | --- |
| Erreur de compilation `E04` | Le module a besoin d'un port à deux entrées analogiques | Utilise `DOOR6`, `DOOR7` ou `DOOR8` |
| Le module ne fonctionne pas | Le câble est branché sur le mauvais port, ou le port dans le code est différent | Compare le câble avec le `DOORn` écrit dans le code |
| On voit toujours `NOIR` ou toujours `BLANC` | Le seuil ne convient pas à ton sol | Regarde les valeurs dans le Moniteur série et règle-le avec `setThreshold` |
| Les valeurs sont désordonnées | Le capteur est trop loin du sol | Rapproche le capteur du sol |

***

## Étape suivante

Pour découvrir les autres modules, va à la section [Utiliser les modules](led.md). Pour voir quel module se branche sur quel port, regarde la page [Plan de la carte](../basics/board-map.md).

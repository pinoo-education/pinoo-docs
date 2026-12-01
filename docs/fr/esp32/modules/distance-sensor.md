---
icon: material/ruler
---

# Qu'est-ce que le capteur de distance à ultrasons ? Comment l'utiliser ?

Le capteur de distance à ultrasons (HC-SR04) envoie un son très aigu que l'oreille humaine ne peut pas entendre, puis il mesure le temps que met ce son pour rebondir sur un objet et revenir. Avec ce temps, il calcule la distance jusqu'à l'objet en centimètres. On l'utilise dans des robots qui évitent les obstacles, et dans des projets comme un capteur de stationnement ou la mesure d'un niveau.

!!! info "Info"

    **Ports où tu peux le brancher :** ports 3, 4, 6, 7, 8 (numérique, deux signaux). Tu peux voir le plan des ports sur la page [Plan de la carte Pinoo ESP32](../basics/board-map.md).

![Capteur de distance à ultrasons, mis en évidence dans le tableau des modules Pinoo](../assets/modul-ultrasonik-mesafe-sensoru.jpg)

***

## 1. Branchement et broches

Ce module doit être branché sur un port de la Pinoo ESP32 qui a les bonnes caractéristiques.

| Modèle de carte | Ports utilisables (Doors) |
| --- | --- |
| **Pinoo ESP32** | Ports 3, 4, 6, 7, 8 |

!!! warning "Attention"

    Le capteur à ultrasons utilise deux broches numériques : **TRIG** (envoie le son, broche pin2 du port) et **ECHO** (écoute l'écho, broche pin4 du port). C'est pour cela qu'il se branche sur les ports numériques à deux signaux. Le capteur fonctionne en 5V : choisis donc le **port 3, 4 ou 7**, qui donnent du 5V. Les ports 6 et 8 donnent du 3,3V au module.

### Schéma de branchement

```mermaid
graph LR
    PinooCard["Carte Pinoo ESP32"] -->|"Port numérique à deux signaux (3, 4, 6, 7, 8)"| RJ11_Kablo["Câble de connexion RJ11"]
    RJ11_Kablo --> Modul["Capteur de distance à ultrasons"]
```

***

## 2. Utilisation avec le Pinoo SDK (Arduino C++)

Le code ci-dessous est un exemple pour ce module, écrit avec le **Pinoo SDK**. Dans l'exemple, le module est branché sur le **port 7**. Tu peux aussi l'ouvrir dans l'Arduino IDE par **Fichier > Exemples > Pinoo Modules > Pinoo\_ESP32 > DistanceSensor** (**File > Examples > Pinoo Modules > Pinoo\_ESP32 > DistanceSensor**).

```cpp
/**
 * @file DistanceSensor.ino
 * @brief Pinoo ESP32 Shield — Exemple d'utilisation du capteur de distance.
 *
 * Cet exemple montre comment mesurer une distance en centimètres avec le
 * capteur de distance à ultrasons (HC-SR04) branché sur le port 7.
 *
 * ATTENTION : le port 7 est un port numérique/analogique à deux broches (Trig=D25, Echo=D26).
 *
 * Exemple de capteur de distance à ultrasons pour Pinoo ESP32 Shield.
 */

#include <Pinoo.h>

#if !defined(ARDUINO_ARCH_ESP32)
  #error "Cet exemple est uniquement pour Pinoo ESP32 Shield."
#endif

// Capteur de distance sur le port 7 (Trig=D25, Echo=D26)
Pinoo_DistanceSensor mesafe(DOOR7);

void setup() {
  Serial.begin(115200);
  mesafe.begin(); // Préparer le capteur
}

void loop() {
  // Mesurer la distance en centimètres
  float cm = mesafe.getDistance();

  Serial.print("Distance : ");
  Serial.print(cm);
  Serial.println(" cm");

  delay(200);
}
```

### Que vas-tu voir ?

Dans le Moniteur série (**Serial Monitor**, 115200 bauds), tu lis `Distance : .. cm`. Plus tu approches ta main du capteur, plus la valeur diminue. S'il n'y a pas d'écho, il affiche `-1`.

***

## 3. Fonctions utilisées

| Fonction | Que fait-elle ? |
| --- | --- |
| `begin()` | Prépare les broches du capteur. |
| `getDistance()` | Donne la distance en centimètres (cm). S'il n'y a pas d'écho (objet trop loin ou absent), elle renvoie `-1`. |

***

## 4. Erreurs fréquentes

| Problème | Cause possible | Solution |
| --- | --- | --- |
| Erreur de compilation `E02` | Le module a besoin d'un port numérique à deux signaux | Utilise `DOOR3`, `DOOR4`, `DOOR6`, `DOOR7` ou `DOOR8` |
| Le module ne fonctionne pas | Le câble est branché sur le mauvais port, ou le port dans le code est différent | Compare le câble avec le `DOORn` écrit dans le code |

***

## Étape suivante

Pour découvrir les autres modules, va à la section [Utiliser les modules](led.md). Pour voir quel module se branche sur quel port, regarde la page [Plan de la carte](../basics/board-map.md).

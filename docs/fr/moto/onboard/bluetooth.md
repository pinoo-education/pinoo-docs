---
icon: material/bluetooth
---

# Qu'est-ce que le Bluetooth ? Comment l'utiliser ?

La Pinoo Moto a un module Bluetooth intégré (**JDY-23**, BLE). Avec l'application **Pinoo Control Center** de ton téléphone, tu peux te connecter à ta carte sans fil et conduire ta voiture, ou échanger des données avec ton propre code. Pas besoin de câble ni de module en plus.

![Le module Bluetooth mis en évidence dans le tableau des modules Pinoo](../assets/moto-modul-bluetooth-modulu.jpg)

***

## 1. Matériel et broches

Ce composant est directement relié au matériel de la carte Pinoo Moto. Tu n'as donc pas besoin de branchement RJ11 externe.

| Caractéristique              | Description / Emplacement   |
| ---------------------------- | --------------------------- |
| **Connexion Pinoo Moto**     | Intégré (sur la carte)      |
| **Module**                   | JDY-23 (BLE)                |
| **Broche**                   | D0 / D1 (ligne série)       |

En bas à gauche de la carte, à côté de la prise Type-C, la **petite carte bleue** est le module Bluetooth JDY-23 :

![Le module Bluetooth JDY-23 mis en évidence sur la carte Pinoo Moto](../assets/moto-kart-bluetooth-jdy23.jpg)

### Schéma du flux de données

```mermaid
graph LR
    PinooCard["Pinoo Moto (intégré)"] -->|"Intégré (EXT BT CEE)"| Modul["Module Bluetooth"]
```

### Se connecter avec le téléphone (Pinoo Control Center)

Installe l'application **Pinoo Control Center** sur ton téléphone. Un programme de véhicule (par exemple la voiture 4x4) doit être téléversé sur la carte.

<div class="pinoo-steps" markdown>

### Allume la carte

Allume la Pinoo Moto avec l'USB ou une alimentation externe. Le module Bluetooth commence à émettre tout seul. Il n'y a pas de code d'appairage.

### Ouvre la connexion Bluetooth dans l'application

Ouvre l'application et choisis un outil sur l'écran d'accueil (par exemple **Contrôle PinooBot**). L'écran de connexion Bluetooth s'ouvre.

### Choisis le type de carte

Dans la partie **Choix de la carte Pinoo**, choisis **Moto**, puis appuie sur **Chercher une carte Pinoo**.

### Trouve la carte et connecte-toi

Au bout de quelques instants, la liste affiche **JDY-23 (Pinoo Kart)**. Appuie sur **Connexion rapide**.

### Conduis

Une fois connecté, l'écran de contrôle s'ouvre : avec la barre **Direction**, tu vas à droite et à gauche, et avec la barre **Accélérateur / Frein**, tu vas en avant et en arrière. Au milieu, il y a le bouton **LED** et les **Vitesses 1–4**. Le bouton marche/arrêt en haut à droite coupe la connexion.

</div>

Au moment de la connexion et de la déconnexion, la carte joue une petite mélodie. Cette mélodie dépend du code qui tourne sur la carte : tu l'entends si l'exemple de voiture 4x4 tourne, mais pas si ton propre code ne gère pas ces commandes.

!!! info "Info"

    Pour l'instant, sur la Moto, **seul le Contrôle PinooBot** (manette) fonctionne. Les outils LED, buzzer, RVB et capteurs seront disponibles pour la Moto quand son programme en direct sera prêt.

!!! warning "Attention"

    Le module Bluetooth partage la ligne série (D0 / D1) qui sert à parler avec l'ordinateur. Ferme le Moniteur série (**Serial Monitor**) quand tu téléverses du code. Les données qui viennent du téléphone peuvent aussi apparaître dans le Moniteur série.

***

## 2. Utilisation avec le Pinoo SDK (Arduino C++)

Le code ci-dessous est un programme de contrôle qui montre l'utilisation de base de ce composant avec le **Pinoo SDK**.

!!! info "Info"

    Pinoo Control Center termine ses commandes par le caractère `#` (par ex. `A40#`, `RON#`). Si ton code doit parler avec cette application, lis les données jusqu'au `#`. L'exemple ci-dessous, lui, lit jusqu'à la fin de la ligne et peut être essayé avec n'importe quelle application de terminal série Bluetooth.

```cpp
/**
 * @file Bluetooth.ino
 * @brief Bilingual (TR/EN) example for Pinoo Bluetooth module.
 * 
 * Bu örnek kart üzerindeki özel sokete bağlı Bluetooth modülünün kullanımını gösterir.
 * This example demonstrates usage of the Bluetooth module connected to the dedicated on-board socket.
 */

#include <Pinoo.h>

// Module Bluetooth (utilise la prise RX/TX dédiée de la carte)
Pinoo_Bluetooth bluetooth;

Pinoo_Led led(DOOR1); // Pour l'exemple, on a branché une LED sur le port 1 (Door 1)

void setup() {
  bluetooth.begin(9600); // Démarrer la communication Bluetooth
  led.begin();
}

void loop() {
  // Vérifier si des données arrivent par Bluetooth
  if (bluetooth.available()) {
    String cmd = bluetooth.readString(); // Lire jusqu'à la fin de la ligne
    
    // Allumer ou éteindre la LED selon la commande reçue
    if (cmd == "AC" || cmd == "ON") {
      led.turnOn();
      bluetooth.println("LED allumée");
    } 
    else if (cmd == "KAPAT" || cmd == "OFF") {
      led.turnOff();
      bluetooth.println("LED éteinte");
    }
  }
}
```

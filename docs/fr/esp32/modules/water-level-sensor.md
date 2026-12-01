---
icon: material/water
---

# Qu'est-ce que le capteur de niveau d'eau ? Comment l'utiliser ?

Le capteur de niveau d'eau (Water Level Sensor) est un capteur d'entrée analogique. Grâce aux pistes de cuivre parallèles qu'il porte, il mesure le changement de résistance qui se produit quand il touche l'eau. On l'utilise pour mesurer la hauteur de l'eau dans des projets d'alarme de pluie, pour surveiller le remplissage d'un réservoir ou dans des systèmes d'arrosage intelligents pour l'agriculture.

!!! info "Info"

    **Ports où tu peux le brancher :** ports 5, 6, 7, 8, 9 (analogiques). Tu peux voir le plan des ports sur la page [Plan de la carte Pinoo ESP32](../basics/board-map.md).

![Capteur de niveau d'eau, mis en évidence dans le tableau des modules Pinoo](../assets/modul-su-seviye-sensoru.jpg)

***

## 1. Branchement et broches

Ce module doit être branché sur un port (door) de la Pinoo ESP32 qui a les bonnes caractéristiques.

| Modèle de carte | Ports utilisables (Doors) |
| --- | --- |
| **Pinoo ESP32** | Ports 5, 6, 7, 8, 9 |

!!! warning "Attention"

    Quand le Wi-Fi est allumé, on ne peut pas faire de lecture analogique sur les **ports 6 et 7** (ces ports sont reliés à l'ADC2, que le Wi-Fi utilise aussi). Dans les projets connectés à Internet, branche ce module sur le **port 5, 8 ou 9**.

### Schéma de branchement

```mermaid
graph LR
    PinooCard["Carte Pinoo ESP32"] -->|"Port analogique (5, 6, 7, 8, 9)"| RJ11_Kablo["Câble de connexion RJ11"]
    RJ11_Kablo --> Modul["Capteur de niveau d'eau"]
```

***

## 2. Utilisation avec le Pinoo SDK (Arduino C++)

Le code ci-dessous est un exemple pour ce module, préparé avec le **Pinoo SDK**. Dans l'exemple, le module est branché sur le **port 8**. Tu peux aussi l'ouvrir dans l'Arduino IDE avec **Fichier > Exemples > Pinoo Modules > Pinoo\_ESP32 > WaterSensor** (**File > Examples > Pinoo Modules > Pinoo\_ESP32 > WaterSensor**).

```cpp
/**
 * @file WaterSensor.ino
 * @brief Pinoo ESP32 Shield — Su Seviyesi Sensörü kullanım örneği.
 *
 * Bu örnek Port 8'e bağlı Su Seviyesi sensöründen su seviyesi miktarını (%)
 * analog olarak okumayı gösterir.
 *
 * UYARI: Port 8 (D32/D33) analog okumayı (ADC) destekler. ESP32 12-bit ADC
 * değeri SDK tarafından otomatik olarak 10-bit (0-1023) aralığına ölçeklenir.
 *
 * Bilingual (TR/EN) Water Level Sensor example for Pinoo ESP32 Shield.
 */

#include <Pinoo.h>

#if !defined(ARDUINO_ARCH_ESP32)
  #error "Cet exemple est uniquement pour le Pinoo ESP32 Shield. / This example is only for Pinoo ESP32 Shield."
#endif

// Capteur de niveau d'eau sur le port 8 / Water Level Sensor on Port 8 (D32)
Pinoo_WaterSensor suSensoru(DOOR8);

void setup() {
  Serial.begin(115200);
  suSensoru.begin(); // Démarrer le capteur / Initialize sensor
}

void loop() {
  // Lire la valeur analogique brute et le pourcentage du niveau
  // Read raw analog value and level percentage
  int hamDeger = suSensoru.readValue();
  int yuzde = map(hamDeger, 0, 1023, 0, 100);

  Serial.print("Valeur brute / Raw: ");
  Serial.print(hamDeger);
  Serial.print(" | Niveau d'eau / Water Level: ");
  Serial.print(yuzde);
  Serial.println("%");

  delay(300);
}
```

### Que vas-tu voir ?

Dans le Moniteur série (115200 bauds), la valeur brute et le niveau d'eau (en pourcentage) s'affichent. Plus tu plonges le capteur dans l'eau, plus la valeur change.

***

## 3. Fonctions utilisées

| Fonction | Que fait-elle ? |
| --- | --- |
| `begin()` | Prépare la broche du capteur. |
| `readValue()` | Donne la valeur analogique brute. La valeur change quand la partie du capteur plongée dans l'eau grandit. |

***

## 4. Erreurs fréquentes

| Symptôme | Cause possible | Solution |
| --- | --- | --- |
| Erreur de compilation `E01` | Le module a été déclaré sur un port qui n'est pas analogique | Utilise `DOOR5`, `DOOR8` ou `DOOR9` |
| Le module ne fonctionne pas | Le câble est branché sur le mauvais port, ou le port du code est différent | Compare le câble avec `DOORn` dans le code |

***

## Étape suivante

Pour découvrir d'autres modules, va à la section [Utiliser les modules](led.md). Pour voir quel module se branche sur quel port, regarde la page [Plan de la carte](../basics/board-map.md).

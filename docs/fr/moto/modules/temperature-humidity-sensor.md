---
icon: material/thermometer
---

# Qu'est-ce que le capteur de température et d'humidité ? Comment l'utiliser ?

Le capteur de température et d'humidité (DHT11) est un module d'entrée numérique qui mesure la température de l'air (°C) et son humidité relative (%). Avec un seul module, tu obtiens deux informations différentes. On l'utilise dans des projets comme une station météo, une serre intelligente ou le suivi du climat d'une pièce.

!!! info "Info"

    **Ports où tu peux le brancher :** port 1, port 2 (numériques). Tu peux voir la carte des ports sur la page [Schéma de la carte Pinoo Moto](../basics/board-map.md).

![Le capteur de température et d'humidité mis en évidence dans le tableau des modules Pinoo](../assets/moto-modul-sicaklik-nem-sensoru.jpg)

***

## 1. Branchement et broches

Ce module doit être branché sur un port de la Pinoo Moto qui a les bonnes caractéristiques.

| Modèle de carte | Ports utilisables |
| --------------- | ----------------- |
| **Pinoo Moto**  | Port 1, port 2    |

!!! warning "Attention"

    Le capteur DHT11 peut donner au maximum une mesure toutes les deux secondes. C'est pour cela qu'on utilise `delay(2000)` dans le code.

### Schéma de branchement

```mermaid
graph LR
    PinooCard["Carte Pinoo Moto"] -->|"Port 1 ou port 2 (violet-vert)"| RJ11_Kablo["Câble de connexion RJ11"]
    RJ11_Kablo --> Modul["Capteur de température et d'humidité"]
```

***

## 2. Utilisation avec le Pinoo SDK (Arduino C++)

Le code ci-dessous est un exemple pour ce module, écrit avec le **Pinoo SDK**. Dans l'exemple, le module est branché sur le **port 1**. Tu peux aussi l'ouvrir dans l'Arduino IDE depuis **Fichier > Exemples > Pinoo Modules > Pinoo\_Moto > TempHumidity** (**File > Examples > Pinoo Modules > Pinoo\_Moto > TempHumidity**).

```cpp
/**
 * @file TempHumidity.ino
 * @brief Exemple pour le capteur de température et d'humidité Pinoo.
 * 
 * Cet exemple montre comment utiliser le module capteur de température et d'humidité (DHT11) branché sur le port 1 (Door 1).
 */

#include <Pinoo.h>

// Capteur de température et d'humidité (DHT11) branché sur le port 1 (numérique)
Pinoo_TempHumidity dht(DOOR1);

void setup() {
  Serial.begin(9600);
  dht.begin(); // Préparer le capteur
}

void loop() {
  // Faire une mesure
  if (dht.read()) {
    float temp = dht.getTemperature();
    float hum = dht.getHumidity();

    Serial.print("Température : ");
    Serial.print(temp);
    Serial.print(" *C | Humidité : ");
    Serial.print(hum);
    Serial.println("%");
  } else {
    Serial.println("Erreur de lecture du capteur");
  }

  delay(2000); // Attendre au moins 2 secondes
}
```

### Que vas-tu voir ?

Dans le Moniteur série (**Serial Monitor**), tu lis toutes les deux secondes `Température : .. *C | Humidité : ..%`. Si la mesure échoue, tu vois `Erreur de lecture du capteur`.

***

## 3. Fonctions utilisées

| Fonction           | Que fait-elle ?                                              |
| ------------------ | ------------------------------------------------------------ |
| `begin()`          | Prépare le capteur.                                          |
| `read()`           | Fait une mesure. Renvoie `true` si elle a réussi.            |
| `getTemperature()` | Donne la température (°C) de la dernière mesure.             |
| `getHumidity()`    | Donne l'humidité (%) de la dernière mesure.                  |

***

## 4. Erreurs fréquentes

| Symptôme                                    | Cause possible                                                          | Solution                                                            |
| ------------------------------------------- | ----------------------------------------------------------------------- | ------------------------------------------------------------------- |
| Erreur de compilation `E13`                 | Le module a été déclaré sur un port qui n'est pas numérique             | Utilise `DOOR1` ou `DOOR2`                                          |
| Le module ne fonctionne pas                 | Le câble est dans le mauvais port, ou le code indique un autre port     | Compare le câble avec le `DOORn` écrit dans ton code                |
| `Erreur de lecture du capteur` s'affiche    | Le câble du capteur est mal branché, ou les mesures sont trop fréquentes | Vérifie le câble et attends au moins 2 secondes entre deux mesures |

Pour plus de solutions, consulte la page [Dépannage](../troubleshooting.md).

***

## Étape suivante

Pour découvrir les autres modules, va à la section [Utilisation des modules](led.md). Pour voir quel module se branche sur quel port, consulte la page [Schéma de la carte](../basics/board-map.md).

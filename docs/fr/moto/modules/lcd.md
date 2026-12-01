---
icon: material/monitor
---

# Qu'est-ce qu'un écran LCD ? Comment l'utiliser ?

Le module écran LCD I2C 1602 est une sortie visuelle que nous utilisons dans nos projets pour afficher des informations sous forme de caractères (valeurs des capteurs, messages d'état, compteurs, etc.). Il a 2 lignes de 16 caractères chacune (16x2).

!!! info "Info"

    **Port où tu peux le brancher :** port 4 (I2C). Tu peux voir la carte des ports sur la page [Schéma de la carte Pinoo Moto](../basics/board-map.md).

![L'écran LCD mis en évidence dans le tableau des modules Pinoo](../assets/moto-modul-lcd-ekran.jpg)

***

## 1. Branchement et broches

Ce module doit être branché sur un port de la Pinoo Moto qui a les bonnes caractéristiques.

| Modèle de carte | Ports utilisables |
| --------------- | ----------------- |
| **Pinoo Moto**  | Port 4            |

!!! warning "Attention"

    L'écran LCD utilise la ligne I2C. Le pilote des moteurs de la Pinoo Moto utilise aussi cette ligne (adresse du pilote 0x40, adresse par défaut de l'écran LCD 0x27) : les deux peuvent donc fonctionner en même temps. Pendant un test sur la Pinoo Moto, l'écran LCD ne s'est pas brouillé quand les moteurs tournaient. Si l'adresse de ton écran est différente, écris `Pinoo_Lcd lcd(DOOR4, adres);` (remplace `adres` par l'adresse de ton écran).

### Schéma de branchement

```mermaid
graph LR
    PinooCard["Carte Pinoo Moto"] -->|"Port 4 (rouge-blanc)"| RJ11_Kablo["Câble de connexion RJ11"]
    RJ11_Kablo --> Modul["Module écran LCD"]
```

***

## 2. Utilisation avec le Pinoo SDK (Arduino C++)

Le code ci-dessous est un exemple pour ce module, écrit avec le **Pinoo SDK**. Dans l'exemple, le module est branché sur le **port 4**. Tu peux aussi l'ouvrir dans l'Arduino IDE depuis **Fichier > Exemples > Pinoo Modules > Pinoo\_Moto > Lcd** (**File > Examples > Pinoo Modules > Pinoo\_Moto > Lcd**).

```cpp
/**
 * @file Lcd.ino
 * @brief Exemple pour le module écran LCD Pinoo.
 * 
 * Cet exemple montre comment utiliser le module écran LCD I2C branché sur le port 4 (Door 4).
 */

#include <Pinoo.h>

// Écran LCD I2C branché sur le port 4 (I2C matériel)
Pinoo_Lcd lcd(DOOR4);

void setup() {
  lcd.begin(); // Préparer l'écran
  
  // Allumer la lumière de fond
  lcd.backlight();

  // Effacer l'écran
  lcd.clear();

  // Écrire un texte
  lcd.print("Pinoo Robotics!");
  
  // Placer le curseur sur la 2e ligne (colonne 0, ligne 1)
  lcd.setCursor(0, 1);
  lcd.print("Ecran LCD I2C");
}

void loop() {
  // Rien à répéter dans la boucle
}
```

### Que vas-tu voir ?

La première ligne de l'écran affiche `Pinoo Robotics!` et la deuxième ligne `Ecran LCD I2C`.

***

## 3. Fonctions utilisées

| Fonction                       | Que fait-elle ?                                                     |
| ------------------------------ | ------------------------------------------------------------------- |
| `begin()`                      | Prépare l'écran.                                                    |
| `backlight() / noBacklight()`  | Allume / éteint la lumière de fond.                                 |
| `clear()`                      | Efface l'écran.                                                     |
| `home()`                       | Ramène le curseur dans le coin en haut à gauche.                    |
| `setCursor(colonne, ligne)`    | Déplace le curseur à la position choisie (colonne 0-15, ligne 0-1). |
| `print(texte) / print(nombre)` | Écrit un texte ou un nombre sur l'écran.                            |

***

## 4. Erreurs fréquentes

| Symptôme                                            | Cause possible                                                      | Solution                                                                                                            |
| --------------------------------------------------- | ------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------- |
| Erreur de compilation `E03`                         | L'écran LCD n'a pas été déclaré sur le port I2C                     | Utilise `DOOR4`                                                                                                     |
| Le module ne fonctionne pas                         | Le câble est dans le mauvais port, ou le code indique un autre port | Compare le câble avec le `DOORn` écrit dans ton code                                                                |
| L'écran est vide ou n'affiche que des petits carrés | `backlight()` n'a pas été appelée, ou l'adresse I2C est différente  | Ajoute la ligne `lcd.backlight()` dans `setup()`. Si l'adresse n'est pas 0x27, écris `Pinoo_Lcd lcd(DOOR4, adres)` |

Pour plus de solutions, consulte la page [Dépannage](../troubleshooting.md).

***

## Étape suivante

Pour découvrir les autres modules, va à la section [Utilisation des modules](led.md). Pour voir quel module se branche sur quel port, consulte la page [Schéma de la carte](../basics/board-map.md).

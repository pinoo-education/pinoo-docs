---
icon: material/vector-polyline
---

# Qu'est-ce que le capteur de suivi de ligne ? Comment l'utiliser ?

Le capteur de suivi de ligne est un module d'entrée qui détecte s'il y a une ligne noire sur le sol. Il a deux capteurs : un à gauche et un à droite. Grâce à ces deux capteurs, tu peux savoir si le robot est à droite de la ligne, à sa gauche ou juste dessus. C'est avec ce module qu'on fabrique les voitures robots qui suivent une ligne.

!!! info "Info"

    **Port où tu peux le brancher :** port 3 (rouge-jaune). Ce module fonctionne en **analogique** : il a besoin d'un port avec deux entrées analogiques. Tu peux voir la carte des ports sur la page [Schéma de la carte Pinoo Moto](../basics/board-map.md).

![Le capteur de suivi de ligne mis en évidence dans le tableau des modules Pinoo](../assets/moto-modul-cizgi-izleme-sensoru.jpg)

***

## 1. Comment ça marche ?

Chaque capteur envoie une lumière infrarouge vers le sol et mesure la lumière qui revient. Un sol blanc renvoie beaucoup de lumière, une ligne noire en renvoie peu. Le capteur donne cette différence sous la forme d'**un nombre entre 0 et 1023**. Selon le sol et la hauteur du capteur, le nombre peut être plus grand sur le blanc ou sur le noir : c'est pourquoi, la première fois, tu regardes les valeurs et tu choisis un **seuil**. Une valeur au-dessus du seuil veut dire « ligne détectée ».

| Capteur gauche | Capteur droit  | Signification                                     |
| -------------- | -------------- | ------------------------------------------------- |
| Ligne détectée | Ligne détectée | Le robot est sur la ligne (ou sur un croisement)  |
| Ligne détectée | Pas de ligne   | La ligne est à gauche, tu dois tourner à gauche   |
| Pas de ligne   | Ligne détectée | La ligne est à droite, tu dois tourner à droite   |
| Pas de ligne   | Pas de ligne   | La ligne est perdue                               |

***

## 2. Branchement et broches

Comme le module donne deux signaux analogiques, il se branche sur le **port 3** de la Pinoo Moto. Les deux broches du port 3 sont seulement des entrées analogiques : c'est parfait pour ce module.

| Modèle de carte | Ports utilisables                            |
| --------------- | -------------------------------------------- |
| **Pinoo Moto**  | Port 3 (le port 4 marche aussi, mais il n'est pas conseillé) |

| Capteur        | Broche du port |
| -------------- | -------------- |
| Capteur gauche | pin4 (A6)      |
| Capteur droit  | pin2 (A7)      |

!!! warning "Attention"

    Les ports 1 et 2 sont des ports numériques : si tu y branches ce module, tu auras une erreur de compilation (`E04`). Le port 4 peut lire en analogique, mais il partage la ligne I2C avec le pilote des moteurs. Comme tu vas utiliser des moteurs dans la voiture qui suit la ligne, branche le module sur le port 3, pas sur le port 4.

### Schéma de branchement

```mermaid
graph LR
    PinooCard["Carte Pinoo Moto"] -->|"Port 3 (rouge-jaune)"| RJ11_Kablo["Câble de connexion RJ11"]
    RJ11_Kablo --> Modul["Capteur de suivi de ligne"]
```

***

## 3. Utilisation avec le Pinoo SDK (Arduino C++)

Le code ci-dessous affiche dans le Moniteur série les valeurs gauche et droite du capteur de suivi de ligne branché sur le port 3, et montre s'il y a une ligne ou non selon le seuil.

```cpp
/**
 * @file LineTracker.ino
 * @brief Exemple pour le module capteur de suivi de ligne Pinoo.
 * 
 * Cet exemple montre comment utiliser le module capteur de suivi de ligne branché sur le port 3 (Door 3).
 * Le module fonctionne en ANALOGIQUE : les capteurs gauche et droit donnent une valeur entre 0 et 1023.
 * Il se branche donc sur un port qui a deux entrées analogiques (le même type de port que le joystick).
 * Les valeurs dépendent du sol et de la hauteur du capteur : regarde d'abord dans le Moniteur série
 * les valeurs sur ton propre sol, puis règle le seuil avec setThreshold().
 * Une valeur au-dessus du seuil veut dire « ligne détectée ».
 */

#include <Pinoo.h>

// Capteur de suivi de ligne branché sur le port 3 (deux entrées analogiques)
Pinoo_LineTracker tracker(DOOR3);

void setup() {
  Serial.begin(9600);
  tracker.begin(); // Préparer le capteur

  // Seuil de la ligne (0-1023, 512 par défaut)
  tracker.setThreshold(512);
}

void loop() {
  // Lire les valeurs des capteurs gauche et droit
  int leftValue = tracker.readLeft();
  int rightValue = tracker.readRight();

  Serial.print("Gauche : ");
  Serial.print(leftValue);
  Serial.print(tracker.isOnLineLeft() ? " (NOIR)" : " (BLANC)");
  Serial.print(" | Droite : ");
  Serial.print(rightValue);
  Serial.println(tracker.isOnLineRight() ? " (NOIR)" : " (BLANC)");

  delay(200);
}
```

Tu peux ouvrir ce code dans l'Arduino IDE depuis **Fichier > Exemples > Pinoo Modules > Pinoo\_Moto > LineTracker** (**File > Examples > Pinoo Modules > Pinoo\_Moto > LineTracker**).

### Que vas-tu voir ?

Ouvre le Moniteur série (**Serial Monitor**) à 9600 bauds. Mets d'abord une feuille de papier blanc sous le capteur, puis du ruban adhésif noir, et regarde les nombres des deux capteurs. Les nombres changent nettement. Choisis un nombre au milieu entre la valeur du blanc et celle du noir, et écris-le dans `tracker.setThreshold(...)`. Ensuite, les lignes passent de `BLANC` à `NOIR`.

***

## 4. Fonctions utilisées

| Fonction             | Que fait-elle ?                                                        |
| -------------------- | ---------------------------------------------------------------------- |
| `begin()`            | Prépare les broches du capteur. On l'appelle une fois dans `setup()`.  |
| `readLeft()`         | Donne la valeur analogique du capteur gauche (0–1023).                 |
| `readRight()`        | Donne la valeur analogique du capteur droit (0–1023).                  |
| `setThreshold(seuil)` | Règle la valeur du seuil pour la ligne (0–1023, 512 par défaut).      |
| `isOnLineLeft()`     | Renvoie `true` si la valeur gauche est au-dessus du seuil.             |
| `isOnLineRight()`    | Renvoie `true` si la valeur droite est au-dessus du seuil.             |

***

## 5. Erreurs fréquentes

| Symptôme                                  | Cause possible                                                       | Solution                                                         |
| ----------------------------------------- | -------------------------------------------------------------------- | ---------------------------------------------------------------- |
| Erreur de compilation `E04`               | Le module a été déclaré sur un port sans deux entrées analogiques    | Utilise `DOOR3`                                                  |
| Les valeurs sont toujours les mêmes       | Le module est branché sur le port 1 ou 2 (ports numériques)          | Branche-le sur le port 3, et vérifie aussi `DOOR3` dans ton code |
| `NOIR` / `BLANC` ne change jamais         | Le seuil ne convient pas à ton sol                                   | Regarde les valeurs dans le Moniteur série, règle avec `setThreshold` |
| Les valeurs sont désordonnées             | Le capteur est trop loin du sol                                      | Rapproche le capteur du sol                                      |

Pour plus de solutions, consulte la page [Dépannage](../troubleshooting.md).

***

## Étape suivante

Tu peux combiner le capteur de suivi de ligne avec des moteurs à courant continu (DC) pour fabriquer une voiture qui suit une ligne. Pour piloter les moteurs DC, consulte la page [Carte des canaux moteur](../motors/channel-map.md).

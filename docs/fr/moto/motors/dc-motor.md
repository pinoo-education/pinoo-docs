---
icon: material/engine
---

# Qu'est-ce qu'un moteur à courant continu ? Comment l'utiliser ?

Le moteur à courant continu (moteur DC) est le moteur le plus courant : il tourne grâce à l'électricité qui vient de la batterie. Les moteurs qui font tourner les roues d'une voiture robot sont en général des moteurs à courant continu. La Pinoo Moto peut piloter **jusqu'à 8 moteurs à courant continu** de façon indépendante. Tu choisis leur sens et leur vitesse avec le code.

***

## 1. Matériel et canaux

Les moteurs à courant continu se branchent de l'extérieur sur les **sorties moteur** de la carte (pas sur les ports RJ11). Les connecteurs blancs sur le bord supérieur de la carte sont les sorties moteur. Dans le code, tu choisis le canal de la sortie sur laquelle tu as branché le moteur :

![Les sorties moteur mises en évidence sur la carte Pinoo Moto](../assets/moto-kart-dc-motor-cikislari.jpg)

| Nom à utiliser dans le code | Bloc pilote |
| --------------------------- | ----------- |
| `MOTOR1`, `MOTOR2`          | Pilote 1    |
| `MOTOR3`, `MOTOR4`          | Pilote 2    |
| `MOTOR5`, `MOTOR6`          | Pilote 3    |
| `MOTOR7`, `MOTOR8`          | Pilote 4    |

Sur la Pinoo Moto, il n'y a pas de moteur « gauche » ou « droit ». Les 8 sorties sont toutes indépendantes : tu branches le moteur de ton choix sur la sortie de ton choix, puis tu écris le nom de cette sortie (`MOTOR1` … `MOTOR8`) dans le code.

!!! info "Info"

    Chaque bloc pilote peut piloter deux moteurs à courant continu. Si tu utilises aussi ce bloc pour un moteur pas à pas ou un servomoteur, il y a un conflit. Pour les détails, regarde la page [Plan des canaux moteur](channel-map.md).

!!! warning "Attention"

    L'électricité des moteurs vient des entrées **VM1 / VM2**. L'USB fait seulement fonctionner la carte, il ne suffit pas pour faire tourner les moteurs. Si un moteur ne tourne pas, vérifie d'abord l'alimentation externe.

!!! danger "Important"

    Dans l'Arduino IDE, la carte choisie doit être **Pinoo AVR Boards > Pinoo Moto**. Si tu choisis « Arduino Uno », le code ne se compile pas et tu obtiens l'erreur `Pinoo.h: No such file or directory`, car la bibliothèque Pinoo n'apparaît que lorsqu'une carte Pinoo est choisie. Dans ce cas, change la carte pour **Pinoo Moto**. Voir [Dépannage](../troubleshooting.md).

***

## 2. Utilisation avec le Pinoo SDK (Arduino C++)

L'exemple ci-dessous fait fonctionner deux moteurs branchés sur les sorties `MOTOR1` et `MOTOR2` dans cet ordre : en avant, arrêt, en arrière, puis frein.

```cpp
/**
 * @file DcMotor.ino
 * @brief Bilingual (TR/EN) example for Pinoo Moto DC motor outputs.
 * 
 * Pinoo Moto üzerinde 8 adet DC motor çıkışı vardır: MOTOR1 ... MOTOR8.
 * "Sol" / "sağ" ayrımı yoktur; her çıkış bağımsızdır ve istediğin motoru istediğin
 * çıkışa bağlayabilirsin. Bu örnek MOTOR1 ve MOTOR2'ye bağlı iki motoru sürer.
 * Sürücü blokları: MOTOR1+MOTOR2, MOTOR3+MOTOR4, MOTOR5+MOTOR6, MOTOR7+MOTOR8.
 * 
 * Pinoo Moto has 8 DC motor outputs: MOTOR1 ... MOTOR8.
 * There is no "left" / "right": every output is independent and you can connect
 * any motor to any output. This example drives two motors on MOTOR1 and MOTOR2.
 * Driver blocks: MOTOR1+MOTOR2, MOTOR3+MOTOR4, MOTOR5+MOTOR6, MOTOR7+MOTOR8.
 */

#include <Pinoo.h>

// Déclarer les moteurs (MOTOR1 ... MOTOR8)
Pinoo_DcMotor motor1(MOTOR1);
Pinoo_DcMotor motor2(MOTOR2);

void setup() {
  motor1.begin();  // Préparer les moteurs
  motor2.begin();
}

void loop() {
  // Faire avancer les moteurs à pleine vitesse
  motor1.setSpeed(255);
  motor2.setSpeed(255);
  delay(2000);

  // Arrêter les moteurs
  motor1.stop();
  motor2.stop();
  delay(1000);

  // Faire reculer les moteurs à pleine vitesse
  motor1.setSpeed(-255);
  motor2.setSpeed(-255);
  delay(2000);

  // Bloquer les moteurs (frein actif)
  motor1.brake();
  motor2.brake();
  delay(2000);
}
```

### Que vas-tu voir ?

Les moteurs tournent 2 secondes en avant, s'arrêtent 1 seconde, tournent 2 secondes en arrière, puis sont freinés pendant 2 secondes, et la boucle recommence. Si un moteur tourne dans le mauvais sens, inverse ses deux fils sur la sortie ou change le signe de la vitesse.

***

## 3. Fonctions

| Fonction                      | Que fait-elle ?                                                                                    |
| ----------------------------- | -------------------------------------------------------------------------------------------------- |
| `Pinoo_DcMotor motor(MOTOR1)` | Déclare le moteur sur le canal `MOTOR1` … `MOTOR8`.                                                |
| `begin()`                     | Démarre le pilote de moteurs. Appelle-la une fois dans `setup()`.                                  |
| `setSpeed(vitesse)`           | Vitesse et sens : `-255` (pleine vitesse en arrière) … `0` (arrêt) … `255` (pleine vitesse en avant). |
| `stop()`                      | Libère le moteur : il ralentit tout seul jusqu'à s'arrêter.                                        |
| `brake()`                     | Bloque le moteur et l'arrête rapidement (frein actif).                                             |

***

## 4. Erreurs fréquentes

| Symptôme                                                                  | Cause possible                                                                 | Solution                                                                                          |
| ------------------------------------------------------------------------- | ------------------------------------------------------------------------------ | ------------------------------------------------------------------------------------------------- |
| Le moteur ne tourne pas du tout                                           | Pas d'alimentation externe (VM1/VM2), ou la carte « Pinoo ONE » est choisie    | Vérifie l'alimentation, choisis la carte **Pinoo Moto**                                           |
| Le moteur tourne à l'envers                                               | Les fils sont branchés à l'envers                                              | Inverse les fils ou utilise `setSpeed(-vitesse)`                                                  |
| Le moteur est très lent / il tremble                                      | Une vitesse trop faible (par ex. 30) ne suffit pas pour faire tourner le moteur | Augmente la vitesse (essaie 100 ou plus)                                                         |
| Le moteur se comporte bizarrement quand il partage un bloc avec un servo  | Deux types de moteurs sont utilisés sur le même bloc pilote                    | Mets le servo et le moteur à courant continu sur des blocs différents, voir [Plan des canaux moteur](channel-map.md) |

***

## 5. Étape suivante

* [Moteur pas à pas](stepper-motor.md)
* [Servomoteur](servo.md)
* [Plan des canaux moteur](channel-map.md)

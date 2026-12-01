---
icon: material/sitemap
---

# Plan des canaux moteur

Sur la Pinoo Moto, les moteurs à courant continu, les moteurs pas à pas et les servomoteurs sont tous commandés par le même **pilote de moteurs à 16 canaux** (PCA9685). Sur cette page, tu apprends quel moteur brancher sur quel canal, et lesquels ne peuvent pas être utilisés en même temps.

***

## 1. Comment fonctionne le système de moteurs ?

![Plan des canaux moteur de la Pinoo Moto](../assets/moto-motor-kanal-haritasi.svg)

Le processeur principal de la carte (ATmega328P) parle avec le pilote de moteurs par la ligne I2C (A4 / A5). Le pilote produit 16 canaux PWM, et ces canaux vont vers 4 puces de commande de moteur TB6612. Chaque puce forme **un bloc de 4 canaux** :

* Un bloc peut piloter **deux moteurs à courant continu**,
* ou **un moteur pas à pas**,
* ou servir de canaux pour des **servomoteurs**.

Les moteurs sont alimentés par les lignes d'alimentation VM1 / VM2.

***

## 2. Tableau des canaux

| Bloc pilote   | Canaux PCA | Moteurs à courant continu              | Moteur pas à pas | Canaux servo |
| ------------- | ---------- | -------------------------------------- | ---------------- | ------------ |
| **Pilote 1**  | 0 – 3      | `MOTOR1` (0, 1) + `MOTOR2` (2, 3)      | `STEPPER1`       | 0 – 3        |
| **Pilote 2**  | 4 – 7      | `MOTOR3` (4, 5) + `MOTOR4` (6, 7)      | `STEPPER2`       | 4 – 7        |
| **Pilote 3**  | 8 – 11     | `MOTOR5` (8, 9) + `MOTOR6` (10, 11)    | `STEPPER3`       | 8 – 11       |
| **Pilote 4**  | 12 – 15    | `MOTOR7` (12, 13) + `MOTOR8` (14, 15)  | `STEPPER4`       | 12 – 15      |

Sur la Moto, il n'y a pas de moteur gauche ou droit : les 8 sorties moteur sont indépendantes les unes des autres, et tu les choisis dans le code avec les noms `MOTOR1` … `MOTOR8`.

!!! danger "Important"

    **Règle importante :** n'utilise pas le même canal avec deux objets moteur différents. Le plus sûr est d'utiliser un bloc pilote pour un seul type de moteur à la fois. Lors d'un test sur la Pinoo Moto, quand `MOTOR1` et `STEPPER1` ont été lancés ensemble, aucun des deux n'a fonctionné correctement.

    * `STEPPER1` utilise tous les canaux 0 à 3. Il ne peut donc pas fonctionner en même temps que `MOTOR1` (canaux 0, 1) et `MOTOR2` (canaux 2, 3).
    * `Pinoo_Servo(2)` utilise le canal 2. Ce canal fait partie des canaux de `MOTOR2`, donc il ne peut pas être utilisé avec `MOTOR2`.
    * `MOTOR1` et `STEPPER2` utilisent des canaux différents : ils peuvent fonctionner ensemble.

***

## 3. Exemple sans conflit

Dans l'exemple ci-dessous, chaque moteur est sur un bloc pilote différent, donc il n'y a pas de conflit :

| Moteur                    | Objet            | Bloc pilote |
| ------------------------- | ---------------- | ----------- |
| Moteur à courant continu  | `MOTOR1`         | Pilote 1    |
| Moteur pas à pas          | `STEPPER2`       | Pilote 2    |
| Servomoteur               | `Pinoo_Servo(8)` | Pilote 3    |

```cpp
#include <Pinoo.h>

// Moteur à courant continu sur le canal MOTOR1 (Pilote 1)
Pinoo_DcMotor dcMotor(MOTOR1);

// Moteur pas à pas sur le canal STEPPER2 (Pilote 2)
Pinoo_Stepper stepper(STEPPER2);

// Servomoteur sur le canal 8 (Pilote 3)
Pinoo_Servo servo(8);

void setup() {
  dcMotor.begin();
  stepper.begin();
  servo.begin();
}

void loop() {
  // 1. Test du moteur à courant continu
  dcMotor.setSpeed(255);   // Pleine vitesse en avant
  delay(1500);
  dcMotor.setSpeed(-255);  // Pleine vitesse en arrière
  delay(1500);
  dcMotor.stop();          // Arrêter le moteur
  delay(1000);

  // 2. Test du moteur pas à pas
  stepper.stepCW(100, 5);  // 100 pas dans le sens des aiguilles d'une montre
  delay(1000);
  stepper.stepCCW(100, 5); // 100 pas dans le sens inverse des aiguilles d'une montre
  delay(1000);
  stepper.stop();          // Libérer les bobines
  delay(1000);

  // 3. Test du servomoteur
  servo.write(0);
  delay(1000);
  servo.write(90);
  delay(1000);
  servo.write(180);
  delay(1000);
  servo.detach();          // Libérer le servomoteur
  delay(2000);
}
```

Tu peux aussi ouvrir ce code dans l'Arduino IDE depuis **Fichier > Exemples > Pinoo Modules > Pinoo\_Moto > Motors\_Control** (**File > Examples > Pinoo Modules > Pinoo\_Moto > Motors\_Control**).

***

## 4. Comment piloter un moteur à courant continu ?

Chaque moteur à courant continu utilise deux canaux : un canal choisit le **sens**, l'autre la **vitesse**.

* `setSpeed(255)` : pleine vitesse en avant.
* `setSpeed(-255)` : pleine vitesse en arrière.
* `setSpeed(0)` ou `stop()` : le moteur est libéré.
* `brake()` : bloque le moteur, sert à l'arrêter rapidement.

La vitesse va de **-255 à 255**.

***

## 5. Erreurs fréquentes

| Symptôme                                          | Cause possible                                                       | Solution                                                                   |
| ------------------------------------------------- | -------------------------------------------------------------------- | -------------------------------------------------------------------------- |
| Le moteur ne tourne pas du tout                   | L'alimentation des moteurs (VM) n'est pas branchée                   | Branche une alimentation adaptée sur l'entrée VM                           |
| Les deux moteurs se comportent bizarrement        | Les canaux d'un même bloc sont utilisés par deux objets différents   | Regarde le tableau et mets chaque moteur sur un bloc pilote différent      |
| Le moteur tourne à l'envers                       | Les fils du moteur sont branchés à l'envers                          | Inverse les fils ou change le signe de la valeur de `setSpeed`             |
| Le moteur ne fonctionne pas sur le canal prévu    | La mauvaise carte est choisie dans l'Arduino IDE                     | Choisis **Pinoo AVR Boards > Pinoo Moto**                                  |

Pour plus de solutions, consulte la page [Dépannage](../troubleshooting.md).

***

## Étape suivante

* [Qu'est-ce qu'un moteur à courant continu et comment l'utiliser ?](dc-motor.md)
* [Qu'est-ce qu'un moteur pas à pas et comment l'utiliser ?](stepper-motor.md)
* [Qu'est-ce qu'un servomoteur et comment l'utiliser ?](servo.md)

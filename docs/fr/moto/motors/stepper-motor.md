---
icon: material/cog-sync
---

# Qu'est-ce qu'un moteur pas à pas ? Comment l'utiliser ?

Le moteur pas à pas est un moteur qui ne fait pas des tours complets d'un coup, mais qui tourne par petits **pas**. Comme tu sais de combien il tourne à chaque pas, on l'utilise dans les imprimantes, les machines CNC et pour placer des objets avec précision. La Pinoo Moto peut piloter **jusqu'à 4 moteurs pas à pas**.

***

## 1. Matériel et canaux

Un moteur pas à pas utilise **un bloc pilote entier** (4 canaux) des sorties moteur de la carte. Les moteurs pas à pas se branchent sur les **connecteurs blancs des bords gauche et droit** de la carte : deux l'un sous l'autre à gauche, deux l'un sous l'autre à droite, soit quatre entrées pour moteurs pas à pas en tout :

![Les entrées des moteurs pas à pas (les quatre connecteurs des bords gauche et droit) mises en évidence sur la carte Pinoo Moto](../assets/moto-kart-step-motor-girisleri.jpg)

| Nom à utiliser dans le code | Bloc pilote | Canaux PCA9685 |
| --------------------------- | ----------- | -------------- |
| `STEPPER1`                  | Pilote 1    | 0 – 3          |
| `STEPPER2`                  | Pilote 2    | 4 – 7          |
| `STEPPER3`                  | Pilote 3    | 8 – 11         |
| `STEPPER4`                  | Pilote 4    | 12 – 15        |

!!! warning "Attention"

    Les canaux de moteur à courant continu d'un bloc ne peuvent pas être utilisés en même temps qu'un moteur pas à pas sur ce bloc. Par exemple, `STEPPER1`, `MOTOR1` et `MOTOR2` utilisent les mêmes canaux. Dans l'exemple de cette page, on a choisi `STEPPER2` pour ne pas entrer en conflit avec le Pilote 1, auquel appartient `MOTOR1`. Pour les détails, regarde la page [Plan des canaux moteur](channel-map.md).

!!! warning "Attention"

    L'électricité du moteur vient des entrées **VM1 / VM2**. L'USB ne suffit pas. La carte choisie doit être **Pinoo AVR Boards > Pinoo Moto**.

***

## 2. Utilisation avec le Pinoo SDK (Arduino C++)

```cpp
/**
 * @file StepperMotor.ino
 * @brief Bilingual (TR/EN) example for Pinoo Stepper motor module.
 * 
 * Bu örnek kartın motor sürücü çıkışına bağlı bir step motorun nasıl kontrol edileceğini gösterir.
 * This example demonstrates how to control a stepper motor connected to the card's motor driver output.
 */

#include <Pinoo.h>

// Moteur pas à pas sur le canal STEPPER2 (Pilote 2, canaux 4-7 du PCA9685)
// Canaux : STEPPER1=0-3, STEPPER2=4-7, STEPPER3=8-11, STEPPER4=12-15
Pinoo_Stepper stepper(STEPPER2);

void setup() {
  stepper.begin(); // Préparer le moteur pas à pas
}

void loop() {
  // Tourner de 64 pas dans le sens des aiguilles d'une montre (5 ms entre chaque pas)
  stepper.stepCW(64, 5);
  delay(1000); // Attendre 1 seconde

  // Tourner de 64 pas dans le sens inverse des aiguilles d'une montre (5 ms entre chaque pas)
  stepper.stepCCW(64, 5);
  delay(1000); // Attendre 1 seconde

  // Libérer les bobines du moteur (pour éviter qu'il chauffe)
  stepper.stop();
  delay(2000); // Attendre 2 secondes
}
```

### Que vas-tu voir ?

Le moteur tourne de 64 pas dans le sens des aiguilles d'une montre, puis de 64 pas dans l'autre sens. Ensuite, les bobines sont libérées (le moteur tourne librement) et la boucle recommence.

***

## 3. Fonctions

| Fonction                          | Que fait-elle ?                                                                                                                         |
| --------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------- |
| `Pinoo_Stepper stepper(STEPPER2)` | Déclare le moteur pas à pas sur le bloc `STEPPER1` … `STEPPER4`.                                                                         |
| `begin()`                         | Démarre le pilote.                                                                                                                      |
| `stepCW(pas, attente_ms)`         | Tourne du nombre de pas donné dans le sens des aiguilles d'une montre. L'attente (5 ms par défaut) est le temps entre deux pas. Plus elle est petite, plus c'est rapide. |
| `stepCCW(pas, attente_ms)`        | Tourne dans le sens inverse des aiguilles d'une montre.                                                                                 |
| `stop()`                          | Coupe l'électricité des bobines. Le moteur ne chauffe pas, mais il ne garde pas sa position.                                            |

!!! info "Info"

    Le nombre de pas nécessaires pour faire un tour dépend du moteur. Essaie d'abord avec `stepCW(64, 5)`, regarde de combien il tourne, puis ajuste le nombre de pas.

***

## 4. Erreurs fréquentes

| Symptôme                                                       | Cause possible                                                          | Solution                                                                          |
| -------------------------------------------------------------- | ----------------------------------------------------------------------- | --------------------------------------------------------------------------------- |
| Le moteur tremble mais ne tourne pas                           | L'attente est trop courte, ou les fils des bobines sont dans le mauvais ordre | Augmente l'attente (par ex. 10 ms), vérifie l'ordre des fils                 |
| Le moteur ne bouge pas du tout                                 | Pas d'alimentation externe, ou la carte « Pinoo ONE » est choisie       | Vérifie l'alimentation VM1/VM2, choisis la carte **Pinoo Moto**                   |
| Un moteur à courant continu tourne aussi et les deux sont bizarres | Tu as utilisé le même bloc à deux endroits (`STEPPER1` + `MOTOR1`)  | Utilise des blocs différents en suivant le [Plan des canaux moteur](channel-map.md) |
| Erreur de compilation avec `Pinoo_Stepper stepper;`            | Sur la Moto, il faut obligatoirement donner un canal                    | Écris `Pinoo_Stepper stepper(STEPPER2);`                                          |

***

## 5. Étape suivante

* [Moteur à courant continu](dc-motor.md)
* [Servomoteur](servo.md)
* [Plan des canaux moteur](channel-map.md)

---
icon: material/rotate-right
---

# Qu'est-ce qu'un servomoteur ? Comment l'utiliser ?

Le servomoteur est un moteur qui va jusqu'à l'**angle** que tu lui donnes (de 0 à 180 degrés) et qui s'arrête là. On l'utilise pour un bras de robot, un loquet de porte ou pour faire tourner une caméra.

![Le module servomoteur mis en évidence dans le tableau des modules Pinoo](../assets/moto-modul-servo-motor-modulu.jpg)

***

## 1. Matériel et canaux

Sur la Pinoo Moto, le servomoteur **ne se branche pas** sur un port RJ11. Il se branche sur **un seul canal** du pilote de moteurs de la carte (PCA9685). Dans le code, tu donnes un numéro de canal entre 0 et 15 avec `Pinoo_Servo(canal)`.

Sur la carte, il y a une rangée de broches de 16 colonnes réservée aux servomoteurs. Elle a trois lignes : **SIGNAL** (jaune) en haut, **VM2** (rouge) au milieu et **GND** en bas. Le fil de signal du servomoteur va sur la ligne SIGNAL, le fil d'alimentation sur la ligne VM2 et le fil de masse sur la ligne GND :

![La rangée de broches SIGNAL, VM2 et GND des servomoteurs mise en évidence sur la carte Pinoo Moto](../assets/moto-kart-servo-signal-pinleri.jpg)

| Plage de canaux | Bloc pilote |
| --------------- | ----------- |
| 0 – 3           | Pilote 1    |
| 4 – 7           | Pilote 2    |
| 8 – 11          | Pilote 3    |
| 12 – 15         | Pilote 4    |

!!! warning "Attention"

    Le canal que tu choisis pour un servomoteur entre en conflit avec le canal correspondant d'un moteur à courant continu ou d'un moteur pas à pas. Par exemple, le canal 8 appartient au même bloc que `MOTOR5` et `STEPPER3`. L'exemple de cette page choisit le canal 8 pour ne pas entrer en conflit avec les canaux utilisés dans les autres exemples de moteurs (`MOTOR1/2`, `STEPPER2`). Pour les détails, regarde la page [Plan des canaux moteur](channel-map.md).

!!! danger "Important"

    Si tu déclares un servomoteur avec un port, comme `Pinoo_Servo(DOOR1)`, tu obtiens une erreur de compilation (**E14**) sur la Moto. Sur la Moto, utilise un numéro de canal pour le servomoteur.

!!! info "Info"

    **Servomoteur et moteur à courant continu dans le même programme :** le pilote de moteurs n'a qu'une seule fréquence PWM. L'appel à `begin()` la règle sur 50 Hz pour le servomoteur. Lors de notre test sur la Pinoo Moto, après l'appel du servomoteur, les moteurs à courant continu ont continué à tourner à la même vitesse : tu peux donc les utiliser ensemble. Mais n'utilise quand même pas le servomoteur et le moteur à courant continu sur le même bloc pilote.

***

## 2. Utilisation avec le Pinoo SDK (Arduino C++)

```cpp
/**
 * @file Servo.ino
 * @brief Bilingual (TR/EN) example for Pinoo Servo motor module.
 * 
 * Bu örnek Pinoo Moto'nun motor sürücüsünün (PCA9685) 8. kanalına bağlı servo motorun nasıl kontrol edileceğini gösterir.
 * Pinoo Moto'da servo bir kapıya (DOOR) değil, motor sürücü kanalına (0-15) bağlanır.
 * This example demonstrates how to control a servo motor connected to channel 8 of the Pinoo Moto motor driver (PCA9685).
 * On Pinoo Moto a servo connects to a motor driver channel (0-15), not to a door.
 */

#include <Pinoo.h>

// Servomoteur branché sur le canal 8 du PCA9685 (Pilote 3)
Pinoo_Servo myServo(8);

void setup() {
  myServo.begin(); // Préparer le servomoteur
}

void loop() {
  // Aller à 0 degré
  myServo.write(0);
  delay(1000);

  // Aller à 90 degrés
  myServo.write(90);
  delay(1000);

  // Aller à 180 degrés
  myServo.write(180);
  delay(1000);
}
```

### Que vas-tu voir ?

Le bras du servomoteur va aux positions 0°, 90° et 180°, à 1 seconde d'intervalle, et la boucle recommence.

***

## 3. Fonctions

| Fonction                    | Que fait-elle ?                                                        |
| --------------------------- | ---------------------------------------------------------------------- |
| `Pinoo_Servo servo(canal)`  | Déclare le servomoteur sur un canal du pilote entre 0 et 15.           |
| `begin()`                   | Démarre le servomoteur (règle la fréquence du pilote sur 50 Hz).       |
| `write(angle)`              | Amène le servomoteur à un angle entre 0 et 180 degrés.                 |
| `read()`                    | Renvoie le dernier angle donné.                                        |
| `detach()`                  | Coupe le signal du servomoteur : il devient libre.                     |

***

## 4. Erreurs fréquentes

| Symptôme                                                                       | Cause possible                                      | Solution                                                       |
| ------------------------------------------------------------------------------ | --------------------------------------------------- | -------------------------------------------------------------- |
| Le servomoteur tremble / pas assez d'électricité                               | Le servomoteur est alimenté par l'USB               | Branche l'alimentation externe sur VM2 (les servos sont alimentés par VM2)                       |
| Le servomoteur ne tourne pas du tout                                           | Le câble est à l'envers ou sur le mauvais canal     | Vérifie le numéro de canal et le sens du câble                 |
| Erreur de compilation E14                                                      | Tu as écrit `Pinoo_Servo(DOOR1)`                    | Utilise un numéro de canal, par exemple `Pinoo_Servo(8)`       |
| J'ai utilisé le même canal pour un servomoteur et un moteur DC / pas à pas     | Conflit de canaux                                   | Regarde le [Plan des canaux moteur](channel-map.md)            |

***

## 5. Étape suivante

* [Moteur à courant continu](dc-motor.md)
* [Moteur pas à pas](stepper-motor.md)
* [Plan des canaux moteur](channel-map.md)

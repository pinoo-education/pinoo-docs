---
icon: material/car
---

# Voiture 4x4 télécommandée en Bluetooth

Dans ce projet, tu vas construire une voiture à quatre roues avec la Pinoo Moto et la piloter avec l'écran manette (gamepad) de l'application **Pinoo Control Center** sur ton téléphone. Avec le levier de direction, tu tournes à droite et à gauche ; avec le levier d'accélération, tu avances et tu recules, et tu passes les vitesses de 1 à 4.

***

## 1. De quoi as-tu besoin ?

| Pièce | Description |
| --- | --- |
| Pinoo Moto | La carte elle-même |
| 4 moteurs DC | Un moteur pour chaque roue |
| Alimentation des moteurs | Une pile externe ou une source d'alimentation sur l'entrée VM1 / VM2. L'USB ne suffit pas pour faire tourner les moteurs |
| Téléphone | Avec l'application **Pinoo Control Center** installée |
| Châssis de voiture | À 4 roues, avec les moteurs montés face à face |

***

## 2. Branchement des moteurs

Chaque moteur se branche sur un canal des sorties moteur de la carte. Dans le code, chaque roue reçoit le canal ci-dessous :

| Roue | Canal utilisé dans le code | Bloc pilote |
| --- | --- | --- |
| Arrière gauche | `MOTOR1` | Pilote 1 |
| Arrière droite | `MOTOR2` | Pilote 1 |
| Avant gauche | `MOTOR7` | Pilote 4 |
| Avant droite | `MOTOR8` | Pilote 4 |

Comme les quatre moteurs sont des moteurs DC et qu'ils sont répartis sur deux blocs différents, il n'y a pas de conflit de canaux. Tu peux voir à quel bloc appartient chaque canal sur la page [Plan des canaux moteur](../motors/channel-map.md).

!!! info "Info"

    Comme les moteurs du côté droit sont montés face à face sur le châssis, s'ils tournent dans le même sens, la roue tourne dans le sens inverse. Le code en tient compte : il donne une vitesse de signe inverse aux moteurs du côté droit (fonction `setRight`). Si un côté recule quand la voiture avance, inverse les deux fils du moteur de ce côté sur la sortie.

***

## 3. Installation étape par étape

<div class="pinoo-steps" markdown>

### Téléverse le code sur la carte
Dans l'Arduino IDE, **Outils > Carte > Pinoo AVR Boards > Pinoo Moto** (**Tools > Board > Pinoo AVR Boards > Pinoo Moto**) doit être sélectionné. Téléverse le code ci-dessous. Au lieu de passer par Fichier > Exemples, tu peux aussi ouvrir le fichier du dossier `example_projects/moto/pinoo_4x4_araba_pinoo_sdk` du SDK.

**Si le module ESP-01 est dans son support, retire-le avant de téléverser.** L'ESP-01, le Bluetooth et l'USB utilisent la même ligne série.

### Branche les moteurs et l'alimentation
Branche les quatre moteurs selon le tableau ci-dessus et alimente les moteurs (VM1 / VM2). Quand la carte s'allume, tu entends un petit bip et les LED RVB s'allument en bleu un instant.

### Connecte-toi avec le téléphone
Ouvre Pinoo Control Center, choisis la carte **Moto**, puis le projet **Voiture 4x4**, et appuie sur **Connexion rapide** pour l'appareil **JDY-23 (Pinoo Kart)** (ou le nom du module Bluetooth externe installé). Pour les étapes détaillées, regarde la page [Bluetooth](../onboard/bluetooth.md). Une fois connectée, la carte joue une petite mélodie.

### Pilote
Avec le levier **Direction** à gauche, tourne à droite et à gauche ; avec le levier **Accélérateur / Frein** à droite, avance et recule. Choisis la vitesse avec les boutons **Vitesse 1–4** au milieu. Le bouton **LED** allume et éteint les LED RVB.

</div>

!!! warning "Attention"

    Pour le premier essai, garde les roues de la voiture en l'air. Ce code n'arrête pas tout seul les moteurs si la connexion est perdue : la voiture continue avec la dernière commande. Si tu coupes la connexion avec le bouton d'alimentation de l'application, la carte reçoit la commande `DCON` et arrête les moteurs.

***

## 4. Le code

Le code ci-dessous est exactement le même que l'exemple du SDK.

```cpp
// ======================================================
//   Carte Pinoo Moto - CONTRÔLE DE VOITURE 4x4 (Pinoo SDK)
//   Fonctionne avec le protocole « Live Firmware » de Pinoo Control Center.
//
//   Chaque commande se termine par '#'. Ex. : A40#  RON#  CONN#
//   (Pour tester depuis le Moniteur série, écris '#' comme fin de ligne, ou choisis « Nouvelle ligne » ; les deux sont acceptés.)
//
//   A[vitesse][direction]#   Déplacement. Vitesse : 0..4 (0 arrêt, 4 pleine vitesse). Direction : 0 avant, 1 arrière, 2 gauche, 3 droite
//   E[côté][direction][vitesse]# Conduite d'un seul côté (conduite croisée). Côté : 0 droite, 1 gauche. Direction : 0 avant, 1 arrière. Vitesse : 0..4
//   C[broche][fréquence 4 chiffres][durée]#  Buzzer. Si la fréquence est 0000, il se tait. Durée = (durée+1) * 250 ms
//   M0[port]#           Démarrer le RGB (cette carte utilise le RGB intégré, ignoré)
//   M1[pixel][RRGGBB]#  Couleur RGB (HEX). Ex. : M10FF0000# -> pixel 0 rouge. Les pixels 0 et 1 sont les LED intégrées
//   M2#                 Afficher le RGB (sur cette carte, M1 applique les couleurs tout de suite)
//   CONN# / DCON#       Mélodies de connexion / déconnexion
//   RON# / ROFF#        Allumer (vert) / éteindre le RGB
//
//   Les anciennes commandes à une lettre (F B L R G H I J S, vitesses 1-4) ont été supprimées ; l'application envoie maintenant les commandes ci-dessus.
// ======================================================

#include <Pinoo.h>

#if !defined(PINOO_BOARD_MOTO)
#error "Outils > Carte > Pinoo AVR Boards > Pinoo Moto doit être sélectionné comme carte."
#endif

// =============================================================
// Déclaration des moteurs / Motor Declarations
// =============================================================
// Plan des canaux PCA9685 de la Pinoo Moto / PCA9685 Channel Map:
//   MOTOR1 → canal 0,1   (Arrière gauche / Left  Rear)
//   MOTOR2 → canal 2,3   (Arrière droite / Right Rear)
//   MOTOR7 → canal 12,13 (Avant gauche   / Left  Front)
//   MOTOR8 → canal 14,15 (Avant droite   / Right Front)
Pinoo_DcMotor leftRear(MOTOR1);
Pinoo_DcMotor rightRear(MOTOR2);
Pinoo_DcMotor leftFront(MOTOR7);
Pinoo_DcMotor rightFront(MOTOR8);

// Composants intégrés / Internal components
Pinoo_Buzzer buzzer(PINOO_INTERNAL_BUZZER, PASSIVE_BUZZER);  // D8
Pinoo_RgbLed rgb(PINOO_INTERNAL_RGB, 2);                     // D9, 2 NeoPixel

// =============================================================
// État / State
// =============================================================
const int MAX_SPEED = 255;        // limite haute de setSpeed / setSpeed maximum
bool rgbEnabled = true;
String rxBuffer = "";             // Tampon des commandes reçues / incoming command buffer

// =============================================================
// Conduite du côté gauche / droit
//   Moteurs du côté gauche : valeur + = avant.
//   Les moteurs du côté droit sont montés face à face, donc pour que valeur + = avant,
//   on donne au moteur le signe inverse. Dans ces fonctions, + = avant pour les deux côtés.
// =============================================================
void setLeft(int speed) {
  leftFront.setSpeed(speed);
  leftRear.setSpeed(speed);
}

void setRight(int speed) {
  rightFront.setSpeed(-speed);
  rightRear.setSpeed(-speed);
}

void stopAllMotors() {
  leftFront.stop();
  leftRear.stop();
  rightFront.stop();
  rightRear.stop();
}

// Déplacements de la commande A / "A" command movements
// Les virages à gauche et à droite sont les mêmes que dans le logiciel de référence de Pinoo Control Center :
//   gauche : côté gauche lentement en arrière, côté droit en avant / left: left side slow backward, right side forward
//   droite : côté gauche en avant, côté droit lentement en avant / right: left side forward, right side slow forward
void drive(int gear, int dir) {
  if (gear <= 0) { stopAllMotors(); return; }
  int s = MAX_SPEED * gear / 4;
  switch (dir) {
    case 0: setLeft(s);      setRight(s);      break;  // avant / forward
    case 1: setLeft(-s);     setRight(-s);     break;  // arrière / backward
    case 2: setLeft(-s / 4); setRight(s);      break;  // gauche / left
    case 3: setLeft(s);      setRight(s / 4);  break;  // droite / right
    default: stopAllMotors(); break;
  }
}

// Commande E : un seul côté / "E" command: one side
void driveSide(bool right, bool forward, int gear) {
  int s = MAX_SPEED * gear / 4;
  if (!forward) s = -s;
  if (right) setRight(s);
  else       setLeft(s);
}

// =============================================================
// Mélodies / Melodies
// =============================================================
void playToggleBeep() {
  buzzer.playTone(880, 120);  delay(150);
  buzzer.playTone(988, 120);  delay(150);
  buzzer.stop();
}

void playConnectMelody() {
  buzzer.playTone(988,  150); delay(180);
  buzzer.playTone(1319, 150); delay(180);
  buzzer.playTone(1760, 250); delay(280);
  buzzer.stop();
}

void playDisconnectMelody() {
  buzzer.playTone(392, 200);  delay(220);
  buzzer.playTone(330, 250);  delay(280);
  buzzer.playTone(262, 400);  delay(420);
  buzzer.stop();
}

// =============================================================
// Aide : HEX à 2 chiffres → nombre / 2-digit HEX → number
// =============================================================
int hexNibble(char c) {
  if (c >= '0' && c <= '9') return c - '0';
  if (c >= 'A' && c <= 'F') return c - 'A' + 10;
  if (c >= 'a' && c <= 'f') return c - 'a' + 10;
  return 0;
}

uint8_t hexByte(const String& s, int pos) {
  return (uint8_t)((hexNibble(s[pos]) << 4) | hexNibble(s[pos + 1]));
}

// =============================================================
// Traitement des commandes / Command handler
// =============================================================
void handleCommand(const String& cmd) {
  if (cmd.length() == 0) return;

  // Commandes de connexion et d'allumage/extinction du RGB (plusieurs lettres) / multi-letter commands
  if (cmd == "CONN") { playConnectMelody(); return; }
  if (cmd == "DCON") { stopAllMotors(); playDisconnectMelody(); return; }
  if (cmd == "RON")  { rgbEnabled = true;  playToggleBeep(); rgb.setColorAll(0, 255, 0); return; }
  if (cmd == "ROFF") { rgbEnabled = false; playToggleBeep(); rgb.clear(); return; }

  char c = cmd[0];

  // A[vitesse][direction] : déplacement / drive
  if (c == 'A' && cmd.length() >= 3) {
    int gear = cmd[1] - '0';
    int dir  = cmd[2] - '0';
    drive(constrain(gear, 0, 4), dir);
  }
  // E[côté][direction][vitesse] : conduite d'un seul côté / one side
  else if (c == 'E' && cmd.length() >= 4) {
    bool right   = (cmd[1] == '0');
    bool forward = (cmd[2] == '0');
    int gear     = constrain(cmd[3] - '0', 0, 4);
    driveSide(right, forward, gear);
  }
  // C[broche][fréquence 4 chiffres][durée] : buzzer
  else if (c == 'C' && cmd.length() >= 7) {
    int note = cmd.substring(2, 6).toInt();
    int mult = cmd[6] - '0';
    if (note <= 0) {
      buzzer.stop();
    } else {
      buzzer.playTone(note, (unsigned long)(mult + 1) * 250UL);
    }
  }
  // M : RGB (M0 démarrer, M1 couleur, M2 afficher)
  else if (c == 'M' && cmd.length() >= 2) {
    if (cmd[1] == '1' && cmd.length() >= 9) {
      int pixel = cmd[2] - '0';
      uint8_t r = hexByte(cmd, 3);
      uint8_t g = hexByte(cmd, 5);
      uint8_t b = hexByte(cmd, 7);
      if (rgbEnabled && pixel >= 0 && pixel < 2) rgb.setColor(pixel, r, g, b);
    }
    // M0 et M2 : rien de plus à faire pour les LED intégrées / no extra action needed
  }
}

// =============================================================
// SETUP
// =============================================================
void setup() {
  Serial.begin(9600);

  // Démarrer les moteurs (démarre aussi le pilote I2C PCA9685)
  leftRear.begin();
  rightRear.begin();
  leftFront.begin();
  rightFront.begin();
  stopAllMotors();

  buzzer.begin();
  rgb.begin();
  rgb.setBrightness(60);
  rgb.clear();

  // Signal de démarrage / Startup signal
  rgb.setColorAll(0, 100, 255);
  buzzer.playTone(1000, 100);
  delay(150);
  buzzer.stop();
  rgb.clear();
}

// =============================================================
// LOOP : remplir le tampon jusqu'à recevoir '#' ou une fin de ligne
// =============================================================
void loop() {
  while (Serial.available()) {
    char ch = (char)Serial.read();
    if (ch == '#' || ch == '\n' || ch == '\r') {
      handleCommand(rxBuffer);
      rxBuffer = "";
    } else if (rxBuffer.length() < 24) {
      rxBuffer += ch;
    } else {
      rxBuffer = "";  // Commande trop longue / abîmée : on la jette / drop an over-long command
    }
  }
}
```

***

## 5. Comment fonctionne le code ?

L'application envoie de courtes commandes à la carte et termine chaque commande par le caractère `#`. Le code rassemble les caractères reçus dans un tampon et traite la commande quand le `#` arrive.

| Commande | Signification | Exemple |
| --- | --- | --- |
| `A[vitesse][direction]#` | Déplacement. Vitesse 0–4 (0 arrêt, 4 pleine vitesse). Direction : 0 avant, 1 arrière, 2 gauche, 3 droite | `A40#` pleine vitesse en avant |
| `E[côté][direction][vitesse]#` | Conduite d'un seul côté (conduite croisée). Côté : 0 droite, 1 gauche. Direction : 0 avant, 1 arrière | `E004#` côté droit en avant à pleine vitesse |
| `C[broche][fréquence 4 chiffres][durée]#` | Buzzer. Si la fréquence est `0000`, il se tait. Durée : (durée + 1) × 250 ms | `C610461#` 1046 Hz, 500 ms |
| `M1[pixel][RRGGBB]#` | Couleur des LED RVB (HEX). Pixels 0 et 1 | `M10FF0000#` première LED en rouge |
| `RON#` / `ROFF#` | Allumer les LED RVB en vert / les éteindre | |
| `CONN#` / `DCON#` | Mélodie de connexion / déconnexion. `DCON` arrête aussi les moteurs | |

Les vitesses 1 à 4 règlent la vitesse sur un quart, la moitié, les trois quarts et la totalité de 255. Dans le code, les virages se font ainsi : pour tourner **à gauche**, le côté gauche recule lentement et le côté droit avance. Pour tourner **à droite**, le côté gauche avance et le côté droit avance lentement. Si tu veux des virages plus serrés ou plus doux, change les valeurs `s / 4` dans la fonction `drive()`.

***

## 6. Erreurs fréquentes

| Symptôme | Cause possible | Solution |
| --- | --- | --- |
| Les moteurs ne tournent pas du tout | Pas d'alimentation des moteurs (VM1 / VM2) | Branche l'alimentation externe |
| La voiture recule quand on lui dit d'avancer | Les fils des quatre moteurs sont inversés | Inverse les fils des moteurs sur la sortie ou change le signe dans `setLeft` / `setRight` |
| La voiture tourne sur elle-même au lieu d'avancer | Les moteurs d'un côté sont branchés à l'envers | Inverse les fils des moteurs de ce côté |
| L'application ne trouve pas la carte | Le mauvais type de carte est choisi ou le Bluetooth du téléphone est désactivé | Choisis **Moto** dans l'application, active le Bluetooth |
| Aucune mélodie à la connexion | Ce code n'est pas téléversé sur la carte | Téléverse le code, sans oublier de retirer l'ESP-01 |
| Le code ne se téléverse pas | L'ESP-01 était dans son support | Retire l'ESP-01, téléverse, puis remets-le |
| Compilation : `Pinoo.h: No such file or directory` | Arduino Uno est choisi comme carte dans l'Arduino IDE | Choisis la carte **Pinoo Moto** |

Pour d'autres solutions, regarde la page [Dépannage](../troubleshooting.md).

***

## Étape suivante

* [Plan des canaux moteur](../motors/channel-map.md) : pour déplacer les moteurs sur d'autres canaux.
* [Moteur DC](../motors/dc-motor.md) : les fonctions `setSpeed`, `stop` et `brake`.

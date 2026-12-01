---
icon: material/wrench
---

# Dépannage

Sur cette page, tu trouveras les problèmes les plus courants que tu peux rencontrer avec la Pinoo Moto, et leurs solutions. Parcours les titres ci-dessous pour trouver ton problème.

***

## 1. La carte n'apparaît pas sur l'ordinateur (impossible de choisir le port)

**Symptôme :** Dans l'Arduino IDE, le port de la carte n'apparaît pas dans le menu **Outils > Port** (**Tools > Port**).

1. **Vérifie le câble :** ton câble Type-C est peut-être seulement un câble de charge. Utilise un câble qui peut **transférer des données**.
2. **Regarde dans le Gestionnaire de périphériques :** sous Windows, vérifie si la carte apparaît sous **Ports (COM et LPT)**. S'il y a un point d'exclamation jaune ou si elle n'apparaît pas du tout, installe le **pilote CH340** : [Télécharger le pilote CH340](https://www.wch-ic.com/downloads/ch341ser_zip.html)
3. **Essaie un autre port USB.**

***

## 2. Le code ne se téléverse pas

**Symptôme :** Pendant le téléversement, une erreur comme `avrdude: stk500_recv(): programmer is not responding` apparaît.

* **Si l'ESP-01 est branché, retire-le.** Le support de l'ESP-01, le Bluetooth et l'USB partagent la même ligne série (D0 / D1). Une fois le code téléversé, tu peux remettre l'ESP-01 à sa place.
* **Vérifie que tu as choisi la bonne carte :** **Outils > Carte > Pinoo AVR Boards > Pinoo Moto** (**Tools > Board > Pinoo AVR Boards > Pinoo Moto**).
* **Vérifie que tu as choisi le bon port :** **Outils > Port**.

Téléverser du code quand le Bluetooth intégré (JDY-23) est présent ne pose pas de problème : cela a été testé sur la Pinoo Moto.

***

## 3. « Pinoo » n'apparaît pas dans les choix de carte

**Symptôme :** Dans le **Gestionnaire de cartes** (**Boards Manager**), la recherche `Pinoo` ne donne aucun résultat.

* Vérifie que tu as copié les **URL du gestionnaire de cartes** en entier. Pour les étapes, regarde la page [Bibliothèque Pinoo Boards](basics/pinoo-boards-library.md).
* Vérifie ta connexion Internet.
* Ferme l'Arduino IDE et rouvre-le.

***

## 4. Erreurs de compilation (E01, E02, ...)

Si tu déclares un module sur un port qui ne lui convient pas, le Pinoo SDK donne, pendant la compilation, une erreur qui commence par `PINOO ERROR [E..]`. Cette erreur existe pour éviter que ta carte soit abîmée.

!!! info "Info"

    Dans la version la plus récente du Pinoo SDK (1.0.4 et suivantes), les messages d'erreur sont écrits avec les ports de la Pinoo Moto (Port 1 – Port 4). Dans les versions plus anciennes, tu peux voir des numéros comme « Port 7, Port 8, Port 9, Port 10 ». Ils appartiennent à la carte Pinoo ONE. **Sur la Pinoo Moto, les ports sont seulement Port 1 – Port 4.** Mets à jour le paquet Pinoo AVR Boards depuis le Gestionnaire de cartes.

| Erreur  | Qu'est-ce que ça veut dire ?                                                                                | Solution sur la Pinoo Moto                                                                |
| ------- | ----------------------------------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------- |
| **E01** | Un module analogique (lumière, potentiomètre, humidité du sol, niveau d'eau) a été déclaré sur un port qui n'est pas analogique | Utilise `DOOR3` ou `DOOR4`                                                       |
| **E02** | Le module a besoin d'un port numérique à deux signaux (distance à ultrasons). Il ne peut pas se brancher sur le port 3 ni le port 4 | Utilise `DOOR1` ou `DOOR2`                                             |
| **E03** | L'écran LCD doit être branché sur le port I2C                                                               | Utilise `DOOR4`                                                                           |
| **E04** | Le joystick ou le capteur de suivi de ligne a besoin d'un port à deux entrées analogiques                   | Utilise `DOOR3` (`DOOR4` est aussi accepté, mais déconseillé car il partage l'I2C avec le pilote moteur) |
| **E13** | Un module numérique (LED, bouton, mouvement, etc.) a été déclaré sur un port qui n'est pas numérique        | Utilise `DOOR1` ou `DOOR2`                                                                |
| **E14** | Un servo a été déclaré sur un port (`Pinoo_Servo(DOOR1)`). Sur la Pinoo Moto, il se branche sur un canal du pilote de servomoteurs | Écris un numéro de canal entre 0 et 15, par exemple `Pinoo_Servo(8)`  |

### Exemple

```cpp
// ERREUR : le capteur de lumière (LDR) est un module analogique, le port 1 est numérique.
Pinoo_Ldr ldr(DOOR1);   // E01

// CORRECT : branche le capteur de lumière sur le port 3.
Pinoo_Ldr ldr(DOOR3);
```

Pour savoir quel module se branche sur quel port, regarde le tableau de la page [Plan de la carte](basics/board-map.md).

***

## 5. Le code ne se compile pas : `Pinoo.h: No such file or directory`

**Symptôme :** La compilation s'arrête avec l'erreur `Pinoo.h: No such file or directory`.

* Dans l'Arduino IDE, c'est **Arduino Uno** (ou une autre carte Arduino) qui est choisi comme carte. La bibliothèque Pinoo n'apparaît que quand une carte Pinoo est sélectionnée. Choisis **Outils > Carte > Pinoo AVR Boards > Pinoo Moto**.
* Si **Pinoo ONE** est sélectionnée, le code se compile mais les canaux moteur de la carte ne fonctionnent pas. Change la carte pour **Pinoo Moto**.

***

## 6. Le module ne fonctionne pas ou aucune valeur n'arrive

| Symptôme                                                        | Cause possible                                                               | Solution                                                                                                          |
| --------------------------------------------------------------- | ---------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------------------------- |
| Rien ne se passe                                                | Le module est branché sur le mauvais port, ou un autre port est écrit dans le code | Compare le câble avec `DOOR1`, `DOOR2`... dans le code                                                      |
| La valeur du capteur ne change jamais                           | `begin()` n'a pas été appelé                                                 | Écris `begin()` dans `setup()` pour chaque module                                                                 |
| L'écran LCD reste vide                                          | Le LCD n'est pas branché sur le port 4, `backlight()` n'a pas été appelé ou l'adresse I2C est différente | Utilise `DOOR4`, écris `lcd.backlight()`, et si l'adresse de l'écran n'est pas `0x27`, indique-la avec `Pinoo_Lcd lcd(DOOR4, adresse)` |
| Des caractères bizarres s'affichent dans le Moniteur série      | La vitesse en bauds ne correspond pas                                        | Règle la vitesse du Moniteur série sur la même valeur que `Serial.begin(...)` dans le code                        |
| Quand le capteur à ultrasons est branché, la LED de la carte clignote vite | La broche 2 du port 1 (D13) est la même que celle de la LED intégrée | C'est normal : le signal TRIG du capteur à ultrasons passe par cette broche                                      |

***

## 7. Les moteurs ne fonctionnent pas

* **Vérifie l'alimentation des moteurs :** les moteurs sont alimentés par les entrées VM1 / VM2. L'USB fait seulement fonctionner la carte.
* **Vérifie qu'il n'y a pas de conflit de canaux :** n'utilise pas le même bloc pilote pour deux types différents. Pour les détails, regarde la page [Plan des canaux moteur](motors/channel-map.md).
* **Choisis la bonne carte :** si **Pinoo Moto** n'est pas sélectionnée dans l'Arduino IDE, les canaux moteur ne fonctionnent pas comme prévu.
* **Vérifie le sens :** si un moteur tourne à l'envers, inverse ses fils ou change le signe de la valeur de vitesse.

***

## 8. Aucune donnée n'arrive par Bluetooth

* Le module Bluetooth partage la même ligne série (D0 / D1) que celle utilisée pour parler avec l'ordinateur. Si le Moniteur série reste ouvert, les données qui arrivent par Bluetooth peuvent se mélanger.
* Vérifie que la ligne `bluetooth.begin(9600)` est bien dans ton code.
* Si tu te connectes depuis ton téléphone avec Pinoo Control Center, choisis **Moto** comme type de carte. L'appareil apparaît sous le nom **JDY-23**, sans mot de passe.

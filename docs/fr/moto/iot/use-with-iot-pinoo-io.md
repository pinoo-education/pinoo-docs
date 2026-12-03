---
icon: material/cloud-sync
---

# Comment utiliser la Pinoo Moto avec iot.pinoo.io ?

La Pinoo Moto est au cœur des projets de robotique grâce à ses puissants pilotes de moteur, ses nombreux ports RJ11 et ses composants intégrés. Quand on associe cette carte à **iot.pinoo.io** (une plateforme IoT basée sur ThingsBoard), on peut surveiller et contrôler notre robot et nos capteurs par Internet, depuis n'importe où dans le monde.

Pour donner à la Pinoo Moto une connexion Internet sans fil, on branche un module externe **ESP-01 (Wi-Fi ESP8266)** dans le support spécial de la carte.

Dans cette nouvelle architecture :

* **ESP-01 (pont transparent) :** on n'écrit dans le code aucun nom de Wi-Fi, aucun mot de passe ni aucun jeton d'accès du serveur. Grâce à la bibliothèque **SmartProv**, le module ouvre au premier démarrage un point d'accès Wi-Fi (Captive Portal). Tu t'y connectes avec ton téléphone et tu enregistres depuis une page web les informations du Wi-Fi de la maison ou de l'école ainsi que ton jeton d'accès `iot.pinoo.io`. L'ESP-01 ne fait que **« recevoir, transmettre, envoyer »** : il envoie directement vers le cloud les données qui viennent de la Pinoo Moto, et il transmet directement à la Pinoo Moto les ordres de contrôle à distance (RPC) qui viennent du cloud.
* **Pinoo Moto (cerveau et logique) :** toute la lecture des capteurs, la commande des moteurs, le pilotage des actionneurs et la définition des fonctions RPC se font du côté de la Pinoo Moto.

***

## 1. Principe de fonctionnement et architecture

Le microcontrôleur **ATmega328P**, au cœur de la Pinoo Moto, et la puce Wi-Fi **ESP-01** travaillent ensemble en parfaite harmonie :

```mermaid
flowchart LR
    Sensors["Capteurs / moteurs Pinoo"] <--> PinooMoto["Pinoo Moto (ATmega328P)\nLit les capteurs / pilote les moteurs / traite les RPC"]
    PinooMoto <-->|"Port série (UART)\n9600 bauds (D0/D1)"| ESP01["ESP-01 (SmartProv)\nPont Wi-Fi et MQTT transparent"]
    ESP01 <-->|"Wi-Fi (MQTT 1883)"| Cloud["iot.pinoo.io\n(cloud ThingsBoard)"]
```

* **Télémétrie (flux montant) :** la Pinoo Moto écrit sur le port série une ligne au format `{"light":80}` ou `{"temp":24}`. L'ESP-01 la récupère et la publie sur le sujet MQTT `v1/devices/me/telemetry`.
* **Contrôle RPC (flux descendant) :** quand on appuie sur un bouton du tableau de bord ThingsBoard, le serveur envoie `{"method":"setMotor","params":180}`. L'ESP-01 récupère ce paquet et l'envoie à la Pinoo Moto par le port série sous la forme de la ligne `RPC:1:{"method":"setMotor","params":180}`. La Pinoo Moto exécute la commande et fait tourner le moteur.

***

## 2. Matériel et broches

Le module ESP-01 a 8 broches. La carte Pinoo Moto possède un connecteur femelle 2x4 spécialement conçu pour ce module.

| Broche ESP-01   | Rôle                                          | Correspondance sur la Pinoo Moto              |
| --------------- | --------------------------------------------- | --------------------------------------------- |
| **VCC**         | Entrée d'alimentation 3,3 V                   | Sortie du régulateur 3,3 V de la carte        |
| **GND**         | Masse (0 V)                                   | Masse du système (GND)                        |
| **TX**          | Envoi des données série (Transmit)            | Pinoo Moto D0 (RX)                            |
| **RX**          | Réception des données série (Receive)         | Pinoo Moto D1 (TX)                            |
| **CH\_PD (EN)** | Activation de la puce                         | 3,3 V (tirée à l'état haut en interne)        |
| **RST**         | Broche de réinitialisation                    | Normalement libre                             |
| **GPIO0**       | Mode normal / mode flash (réinitialisation d'usine) | À l'état haut / libre en fonctionnement normal |
| **GPIO2**       | LED d'état                                    | Indicateur d'état                             |

!!! warning "Attention"

    **ATTENTION À LA TENSION DE 3,3 V :** le module ESP-01 fonctionne uniquement en 3,3 V. S'il est alimenté en 5 V, il peut être endommagé pour toujours. Le support intégré de la carte Pinoo Moto fait automatiquement cette conversion de tension.

***

## 3. Comment programmer le module ESP-01 ?

Le module ESP-01 n'a pas de prise USB. Pour y téléverser le firmware, on utilise donc un programmateur USB :

### Méthode 1 : avec un adaptateur USB de programmation ESP-01 (recommandé)

Les adaptateurs USB ESP-01 avec puce CH340, faciles à trouver dans le commerce, sont la solution la plus pratique :

1. **S'il y a un interrupteur de mode programmation :** mets le petit interrupteur à glissière sur `PROG`, branche l'ESP-01 et connecte l'adaptateur à un port USB de l'ordinateur.
2. **S'il n'y a pas d'interrupteur :** relie temporairement la broche `GPIO0` et la broche `GND` de l'ESP-01 avec un cavalier ou un bouton. Dès que tu le branches en USB, le module démarre en mode programmation.

### Méthode 2 : avec un convertisseur USB-TTL (FTDI / CP2102)

* **USB-TTL 3.3V** -> ESP-01 VCC et CH\_PD (EN)
* **USB-TTL GND** -> ESP-01 GND et GPIO0 (doit être relié à GND pendant le téléversement)
* **USB-TTL RX** -> ESP-01 TX
* **USB-TTL TX** -> ESP-01 RX

***

## 4. Installation de l'Arduino IDE

Pour l'ESP-01, tu n'as pas besoin d'installer séparément les bibliothèques **PubSubClient** et **SmartProv** (ni de les ajouter en ZIP) : elles sont toutes les deux fournies avec le paquet **Pinoo ESP8266 Boards**. Pour cela, on installe deux paquets : le noyau ESP8266 et Pinoo ESP8266 Boards. Le paquet Pinoo utilise le noyau du paquet ESP8266.

<div class="pinoo-steps" markdown>

### Ajoute les adresses du gestionnaire de cartes

Dans le menu **Fichier > Préférences** (**File > Preferences**), ajoute ces deux adresses (chacune sur sa propre ligne) dans le champ **URL de gestionnaire de cartes supplémentaires** (**Additional boards manager URLs**). Si tu en as déjà ajouté une pour Pinoo AVR / ESP32, ajoute seulement celle qui manque :

```
https://arduino.esp8266.com/stable/package_esp8266com_index.json
https://raw.githubusercontent.com/mobilitysoftware/pinoo_boards_arduino/main/package_pinoo_index.json
```

### Installe le noyau ESP8266

Dans le menu **Outils > Carte > Gestionnaire de carte...** (**Tools > Board > Boards Manager...**), cherche `esp8266` et installe le paquet **esp8266 by ESP8266 Community**. La carte Pinoo ESP-01 a été testée avec la version **3.1.2**.

### Installe le paquet Pinoo ESP8266 Boards

Dans le même gestionnaire de carte, cherche `Pinoo ESP8266 Boards` et clique sur **Installer** (**Install**). Les bibliothèques SmartProv et PubSubClient sont déjà incluses dans ce paquet.

### Choisis la carte

Choisis **Outils > Carte > Pinoo ESP8266 Boards > Pinoo ESP-01 (ESP8266)** (**Tools > Board > Pinoo ESP8266 Boards > Pinoo ESP-01 (ESP8266)**). La taille de la mémoire flash (1MB, FS 64KB) et la vitesse de téléversement (115200) sont déjà réglées dans cette définition de carte. Il te suffit de choisir comme **Port** le port COM de l'adaptateur ESP-01.

</div>

!!! info "Info"

    Si tu travaillais avant avec « Generic ESP8266 Module » et un SmartProv installé à la main, il est conseillé de supprimer SmartProv et PubSubClient de ton propre dossier de bibliothèques et de passer au paquet Pinoo. Deux versions différentes peuvent provoquer des conflits de compilation.

***

## 5. Code du firmware SmartProv de l'ESP-01 (pont transparent)

Ce code est exactement le même que l'exemple `examples/Pinoo_Moto/ThingsBoard_ESP01/ESP01_ThingsBoard_Firmware` du SDK. Tu peux aussi l'ouvrir dans l'Arduino IDE depuis **Fichier > Exemples > Pinoo > Pinoo\_Moto > ThingsBoard\_ESP01** (**File > Examples > Pinoo > Pinoo\_Moto > ThingsBoard\_ESP01**).

Téléverse le programme ci-dessous sur ton module ESP-01. **Tu n'as besoin d'écrire aucun mot de passe Wi-Fi ni aucun jeton d'accès dans le code !**

```cpp
/**
 * @file ESP01_ThingsBoard_Firmware.ino
 * @brief Pont IoT transparent à configuration intelligente (SmartProv) pour la Pinoo Moto
 * 
 * Ce programme se téléverse sur le module ESP-01 (ESP8266).
 * 
 * CARACTÉRISTIQUES :
 * 1. Portail captif SmartProv :
 *    - Au premier démarrage, ou s'il ne peut pas se connecter au réseau, il ouvre un point d'accès Wi-Fi (AP) nommé "Pinoo_Moto_IoT_XXXX".
 *    - L'utilisateur s'y connecte avec un téléphone ou un ordinateur et saisit le réseau Wi-Fi, son mot de passe et le jeton / serveur ThingsBoard.
 *    - Aucune information Wi-Fi ou API n'est écrite en dur (hardcoded) dans le code !
 * 
 * 2. Ligne de communication transparente "recevoir - transmettre - envoyer" :
 *    - L'ESP-01 ne contient aucune logique de capteur ou de moteur.
 *    - Il publie directement sur ThingsBoard les lignes de télémétrie (au format JSON) qui arrivent de la Pinoo Moto par le port série.
 *    - Il transmet directement à la Pinoo Moto, par le port série, les ordres de contrôle à distance (RPC) qui viennent de ThingsBoard.
 *    - Quand la commande "SYS:RESET_WIFI" arrive de la Pinoo Moto, il efface les informations réseau enregistrées et repasse en mode configuration.
 *    - Kart Pinoo Kontrol Merkezi ile aktive edildiyse Pinoo Moto token'ı "SYS:TOKEN:<token>" ile verir.
 *      Bu durumda kurulum sayfasında token kutusu boş bırakılabilir. Aktivasyon token'ı varsa
 *      kurulum sayfasındaki token'dan önce gelir (eski bir token sayfada kalmış olabilir).

 * 
 * Matériel :
 *   - ESP-01 (ESP8266, 1MB Flash)
 *   - Port série : 9600 bauds (compatible avec la Pinoo Moto)
 * 
 * Bibliothèques (toutes fournies avec le paquet "Pinoo ESP8266 Boards", à ne pas installer séparément) :
 *   - SmartProv (v2.1.3+)
 *   - PubSubClient (TBPubSubClient)
 * Carte dans l'Arduino IDE : Outils > Carte > Pinoo ESP8266 Boards > Pinoo ESP-01 (ESP8266)
 * 
 * @author Pinoo Robotics
 */

#define SP_AP_PREFIX        "Pinoo_Moto_IoT" // Nom de l'AP de configuration : Pinoo_Moto_IoT_XXXX
#define SP_RESET_PIN        0                // GPIO0 (bouton de réinitialisation d'usine)
#define SP_LED_PIN          2                // GPIO2 (LED d'état)
#define SP_RESET_HOLD_MS    3000             // Durée d'appui pour réinitialiser

#define MQTT_MAX_PACKET_SIZE 512             // Taille de paquet MQTT suffisante pour ThingsBoard

#include <ESP8266WiFi.h>
#include <PubSubClient.h>
#include <SmartProv.h>

// =============================================================================
// OBJETS ET DÉFINITIONS
// =============================================================================
SmartProv prov;
WiFiClient espClient;
PubSubClient mqttClient(espClient);

#define SERIAL_BAUD 9600

// Paramètres de configuration ThingsBoard
String tbServer = "iot.pinoo.io";
int    tbPort   = 1883;
String tbToken  = "";
bool   tokenFromBoard  = false;  // Pinoo Moto aktivasyon token'ı verdi mi? (verdiyse o kullanılır)

unsigned long lastMqttRetry = 0;
bool tbConnectedLast = false;

// =============================================================================
// FONCTION DE RAPPEL (CALLBACK) RPC (CONTRÔLE À DISTANCE) THINGSBOARD
// =============================================================================
// Transmet telles quelles à la Pinoo Moto les commandes RPC venant de ThingsBoard (pont transparent).
void onMqttMessage(char* topic, byte* payload, unsigned int length) {
  String message = "";
  for (unsigned int i = 0; i < length; i++) {
    message += (char)payload[i];
  }

  // Format du sujet : v1/devices/me/rpc/request/{requestId}
  String topicStr = String(topic);
  String requestId = "";
  int lastSlash = topicStr.lastIndexOf('/');
  if (lastSlash != -1) {
    requestId = topicStr.substring(lastSlash + 1);
  }

  // Format transmis à la Pinoo Moto :
  // RPC:<requestId>:<payload_json>
  // Ex. : RPC:1:{"method":"setMotor","params":180}
  Serial.print("RPC:");
  Serial.print(requestId);
  Serial.print(":");
  Serial.println(message);
}

// =============================================================================
// CONNEXION MQTT À THINGSBOARD
// =============================================================================
boolean connectThingsBoard() {
  if (tbToken.length() == 0) {
    Serial.println("[ERROR:TB_TOKEN_EMPTY]");
    return false;
  }

  Serial.println("[STATUS:TB_CONNECTING]");
  // Avec le MQTT de ThingsBoard, le nom d'utilisateur est le jeton de l'appareil (Device Token) et le mot de passe est vide.
  if (mqttClient.connect("PinooMoto_Bridge", tbToken.c_str(), NULL)) {
    Serial.println("[STATUS:TB_CONNECTED]");
    // Écouter les commandes RPC
    mqttClient.subscribe("v1/devices/me/rpc/request/+");
    tbConnectedLast = true;
    return true;
  } else {
    Serial.print("[ERROR:TB_CONNECT_FAILED:");
    Serial.print(mqttClient.state());
    Serial.println("]");
    tbConnectedLast = false;
    return false;
  }
}

// =============================================================================
// SETUP
// =============================================================================
void setup() {
  Serial.begin(SERIAL_BAUD);
  delay(100);

  Serial.println("\n[PINOO_MOTO_ESP01_SMARTPROV_START]");

  // Ajouter des champs de formulaire personnalisés à la page de configuration SmartProv
  // Ces champs apparaissent devant l'utilisateur sur la page du portail captif :
  prov.addField("tb_token",  "Jeton d'acces de l'appareil ThingsBoard (Access Token)", "Colle le jeton ici");
  prov.addField("tb_server", "Adresse du serveur ThingsBoard",              "iot.pinoo.io");
  prov.addField("tb_port",   "Port ThingsBoard (standard : 1883)",      "1883");

  // Démarrer SmartProv
  prov.begin(SP_RESET_PIN, SP_LED_PIN);

  // Fonction de rappel exécutée quand le Wi-Fi est connecté
  prov.onConnected([]() {
    Serial.println("[STATUS:WIFI_CONNECTED]");
    Serial.print("[INFO:IP:");
    Serial.print(prov.getIP());
    Serial.println("]");

    // Lire depuis la mémoire flash les paramètres ThingsBoard enregistrés
    String savedServer = prov.getField("tb_server");
    String savedPort   = prov.getField("tb_port");
    String savedToken  = prov.getField("tb_token");

    if (savedServer.length() > 0) tbServer = savedServer;
    if (savedPort.length() > 0)   tbPort   = savedPort.toInt();
    if (savedToken.length() > 0 && !tokenFromBoard) tbToken = savedToken;

    Serial.print("[INFO:TB_SERVER:");
    Serial.print(tbServer);
    Serial.println("]");

    mqttClient.setServer(tbServer.c_str(), tbPort);
    mqttClient.setCallback(onMqttMessage);

    connectThingsBoard();
  });
}

// =============================================================================
// LOOP
// =============================================================================
void loop() {
  // 1. Mettre à jour la machine d'états SmartProv (portail captif / connexion Wi-Fi)
  prov.update();

  // En mode configuration (AP ouvert)
  if (prov.isSetupMode()) {
    // On peut signaler régulièrement à la Pinoo Moto qu'on est en mode configuration
    static unsigned long lastSetupNotify = 0;
    if (millis() - lastSetupNotify > 5000) {
      lastSetupNotify = millis();
      Serial.println("[STATUS:SETUP_MODE]");
    }
  }

  // 2. Gestion du Wi-Fi et du MQTT
  if (prov.isConnected()) {
    if (!mqttClient.connected()) {
      if (tbConnectedLast) {
        Serial.println("[STATUS:TB_DISCONNECTED]");
        tbConnectedLast = false;
      }

      unsigned long now = millis();
      if (now - lastMqttRetry > 5000) {
        lastMqttRetry = now;
        connectThingsBoard();
      }
    } else {
      mqttClient.loop();
    }
  }

  // 3. PONT TRANSPARENT : lire les données qui arrivent de la Pinoo Moto par le port série
  if (Serial.available()) {
    String line = Serial.readStringUntil('\n');
    line.trim();

    if (line.length() > 0) {
      // ENVOI DE LA TÉLÉMÉTRIE :
      // Si la Pinoo Moto a envoyé directement une ligne JSON {"temp":25,...} ou TELEMETRY:{...}
      if (line.startsWith("{") && line.endsWith("}")) {
        if (mqttClient.connected()) {
          mqttClient.publish("v1/devices/me/telemetry", line.c_str());
          Serial.println("[STATUS:TELEMETRY_SENT]");
        } else {
          Serial.println("[ERROR:TB_NOT_CONNECTED]");
        }
      }
      else if (line.startsWith("TELEMETRY:") || line.startsWith("telemetry:")) {
        String payload = line.substring(line.indexOf(':') + 1);
        payload.trim();
        if (mqttClient.connected()) {
          mqttClient.publish("v1/devices/me/telemetry", payload.c_str());
          Serial.println("[STATUS:TELEMETRY_SENT]");
        } else {
          Serial.println("[ERROR:TB_NOT_CONNECTED]");
        }
      }
      // ENVOI D'ATTRIBUTS :
      // Si la Pinoo Moto veut envoyer des caractéristiques de la carte (ex. : ATTR:{"firmware":"1.0"})
      else if (line.startsWith("ATTR:") || line.startsWith("attr:")) {
        String payload = line.substring(line.indexOf(':') + 1);
        payload.trim();
        if (mqttClient.connected()) {
          mqttClient.publish("v1/devices/me/attributes", payload.c_str());
          Serial.println("[STATUS:ATTR_SENT]");
        }
      }
      // RÉPONSE RPC :
      // S'il faut renvoyer un résultat RPC à ThingsBoard (ex. : RPC_RESP:1:{"status":"ok"})
      else if (line.startsWith("RPC_RESP:")) {
        int firstColon = line.indexOf(':');
        int secondColon = line.indexOf(':', firstColon + 1);
        if (secondColon != -1) {
          String reqId = line.substring(firstColon + 1, secondColon);
          String respPayload = line.substring(secondColon + 1);
          String topic = "v1/devices/me/rpc/response/" + reqId;
          if (mqttClient.connected()) {
            mqttClient.publish(topic.c_str(), respPayload.c_str());
          }
        }
      }
      // AKTİVASYON TOKEN'I:
      // Pinoo Moto, Pinoo Kontrol Merkezi aktivasyonunda kaydedilen token'ı gönderir
      // (SYS:TOKEN:<token>). Kurulum sayfasındaki token'dan önce gelir.
      // Token is kept in RAM only; Pinoo Moto sends it again after every restart.
      else if (line.startsWith("SYS:TOKEN:")) {
        String t = line.substring(10);
        t.trim();
        if (t.length() > 0 && t.length() < 64 && t != tbToken) {
          tbToken = t;
          tokenFromBoard = true;
          Serial.println("[STATUS:TOKEN_FROM_BOARD]");
          if (mqttClient.connected()) mqttClient.disconnect();
          lastMqttRetry = 0;  // hemen yeniden bağlan / reconnect right away
        }
      }
      // ORDRE SYSTÈME / RÉINITIALISATION DES RÉGLAGES :
      // Si on veut réinitialiser le Wi-Fi / le jeton avec un bouton de la Pinoo Moto
      else if (line == "SYS:RESET_WIFI" || line == "RESET_WIFI") {
        Serial.println("[ACTION:RESETTING_CREDENTIALS]");
        prov.resetCredentials();
      }
      // DEMANDE D'ÉTAT
      else if (line == "SYS:STATUS?" || line == "STATUS?") {
        Serial.print("[STATUS:WIFI=");
        Serial.print(prov.isConnected() ? "CONNECTED" : (prov.isSetupMode() ? "SETUP_MODE" : "DISCONNECTED"));
        Serial.print(",TB=");
        Serial.print(mqttClient.connected() ? "CONNECTED" : "DISCONNECTED");
        Serial.println("]");
      }
    }
  }
}
```

***

## 6. Comment faire la première configuration (provisioning) avec SmartProv ?

Une fois le firmware téléversé, quand l'appareil démarre pour la première fois, il ne trouve aucun réseau enregistré et passe donc en mode configuration :

1. Ouvre les réglages Wi-Fi de ton téléphone ou de ton ordinateur.
2. Connecte-toi au réseau **`Pinoo_Moto_IoT_XXXX`** qui apparaît dans la liste.
3. Dès que tu es connecté, la **page de configuration SmartProv** s'ouvre automatiquement dans ton navigateur (si elle ne s'ouvre pas, va à l'adresse `192.168.4.1` dans le navigateur).
4. **Choix du Wi-Fi :** les réseaux autour de toi sont recherchés ; choisis le réseau de ta maison ou de ton école et entre son mot de passe.
5. **Informations ThingsBoard :**
   * **Jeton de l'appareil ThingsBoard :** si tu as [activé ta carte avec le Pinoo Control Center](activation.md), **laisse-le vide** : le jeton est enregistré dans la Pinoo Moto et donné automatiquement à l'ESP-01. Sinon, colle le jeton d'accès de l'appareil (Access Token) que tu as obtenu sur [iot.pinoo.io](https://iot.pinoo.io).
   * **Adresse du serveur ThingsBoard :** tu peux laisser la valeur par défaut `iot.pinoo.io`.
   * **Port ThingsBoard :** tu peux laisser la valeur standard `1883`.
6. Clique sur le bouton **Enregistrer (Save)**.
7. Le module écrit les informations dans sa mémoire permanente, redémarre et se connecte directement à ton réseau Wi-Fi et au serveur ThingsBoard !

!!! warning "Attention"

    En mode configuration, la LED RVB de la Pinoo Moto s'allume en **orange**. Si tu déplaces l'appareil vers un nouveau réseau ou si tu changes de jeton, tu dois revenir dans ce mode.

!!! success "Réussi"

    **Si tu veux modifier à nouveau les réglages :**

    * tu peux maintenir la broche GPIO0 de l'ESP-01 reliée à GND pendant 3 secondes,
    * envoyer la commande `SYS:RESET_WIFI` par le port série,
    * ou lancer la commande `resetWifi` depuis le tableau de bord ThingsBoard.

    Le module efface sa mémoire et rouvre le mode de configuration AP.

***

## 7. TRÈS IMPORTANT : règle pour téléverser du code sur la Pinoo Moto

!!! danger "Important"

    **RÈGLE DU CONFLIT DE PORT SÉRIE :** le microcontrôleur de la carte Pinoo Moto (ATmega328P) partage **les mêmes broches D0 (RX) et D1 (TX)** avec son port USB Type-C et avec le support de l'ESP-01.

    * **Quand tu téléverses du code sur la Pinoo Moto depuis l'ordinateur avec le câble USB, RETIRE TEMPORAIREMENT le module ESP-01 de son support.**
    * Une fois le téléversement terminé, tu peux remettre l'ESP-01 dans son support, même si le câble USB reste branché.
    * Sinon, ton ordinateur ne pourra pas communiquer avec la carte et tu auras l'erreur `avrdude: stk500_recv(): programmer is not responding` !

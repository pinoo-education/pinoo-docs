---
icon: material/chart-line
---

# Afficher sur iot.pinoo.io les données de la Pinoo Moto

Dans ce projet, nous allons envoyer vers la plateforme **iot.pinoo.io**, grâce au pont Wi-Fi ESP-01, les données d'environnement lues par un capteur branché sur la Pinoo Moto (par exemple un **capteur de lumière/LDR** branché sur le **port 3**). Nous allons ensuite les afficher sur le web avec une jauge en direct (gauge) et des graphiques d'historique.

Avec les composants de contrôle du tableau de bord web (interrupteur et curseur), nous allons aussi commander à distance le **moteur DC**, le **buzzer intégré** et la **LED RVB** de la Pinoo Moto.

***

## 1. Architecture du projet

```mermaid
sequenceDiagram
    participant Sensor as Capteur Pinoo (LDR)
    participant Moto as Pinoo Moto (ATmega328P)
    participant ESP as ESP-01 (pont SmartProv)
    participant TB as iot.pinoo.io (tableau de bord)

    Note over Sensor,Moto: Une mesure toutes les 3 secondes
    Sensor->>Moto: Niveau de lumière (ex. : 82 %)
    Moto->>ESP: Serial: {"light": 82}
    ESP->>TB: MQTT Telemetry (v1/devices/me/telemetry)
    TB->>TB: La jauge et le graphique se mettent à jour en direct
    
    Note over TB,Moto: Contrôle à distance du moteur / des actionneurs (RPC)
    TB->>ESP: MQTT RPC: {"method":"setMotor","params":200}
    ESP->>Moto: Serial: RPC:1:{"method":"setMotor","params":200}
    Moto->>Moto: handleRpc() -> le moteur DC tourne à la vitesse 200 !
    Moto->>ESP: Serial: RPC_RESP:1:{"status":"ok"}
    ESP->>TB: MQTT Response: v1/devices/me/rpc/response/1
```

***

## 2. Code Arduino de la Pinoo Moto (client et gestionnaire RPC)

Toute l'intelligence du robot et le contrôle des actionneurs se trouvent dans la Pinoo Moto. Comme l'ESP-01 sert seulement de pont, quand tu ajoutes un nouveau moteur ou un nouveau capteur, il te suffit de mettre à jour le code de la Pinoo Moto !

!!! danger "Important"

    **RAPPEL IMPORTANT :** quand tu téléverses le code sur la carte Pinoo Moto par USB, **retire temporairement le module ESP-01 de son support.** Une fois le téléversement terminé, remets l'ESP-01 à sa place.

Ce code est exactement le même que l'exemple `examples/Pinoo_Moto/ThingsBoard_ESP01/PinooMoto_ThingsBoard_Client` du SDK (Pinoo SDK 1.0.5 et plus récent). Tu peux aussi l'ouvrir dans l'Arduino IDE depuis **Fichier > Exemples > Pinoo > Pinoo\_Moto > ThingsBoard\_ESP01** (**File > Examples > Pinoo > Pinoo\_Moto > ThingsBoard\_ESP01**).

```cpp
/**
 * @file PinooMoto_ThingsBoard_Client.ino
 * @brief Client ThingsBoard intelligent et gestionnaire RPC pour la Pinoo Moto
 * 
 * Ce programme se téléverse sur la carte Pinoo Moto (ATmega328P).
 * Il communique avec le module ESP-01 de la carte (programmé avec SmartProv)
 * par le port série (9600 bauds).
 * 
 * PRINCIPE DE FONCTIONNEMENT :
 * 1. L'ESP-01 est un "pont transparent" ; il gère la connexion Wi-Fi et ThingsBoard.
 * 2. La Pinoo Moto contient toute la logique du robot et les définitions RPC :
 *    - Elle lit les capteurs et envoie les données à l'ESP-01 au format JSON (envoi de télémétrie).
 *    - Elle analyse les commandes de contrôle à distance (RPC) venant de ThingsBoard et fait fonctionner les moteurs/actionneurs.
 *    - Si besoin, elle renvoie une réponse RPC (response) à ThingsBoard.
 *    - Elle peut réinitialiser les réglages Wi-Fi de l'ESP-01 à partir d'un état ou d'un bouton de la carte ("SYS:RESET_WIFI").
 * 3. Kart Pinoo Kontrol Merkezi ile aktive edildiyse iot.pinoo.io token'ı Pinoo Moto'nun
 *    EEPROM'unda durur. Bu yazılım onu ESP-01'e "SYS:TOKEN:<token>" satırıyla verir; böylece
 *    ESP-01 kurulum sayfasında token kutusu boş bırakılabilir (aktivasyon token'ı önceliklidir).
 * 4. Pinoo Kontrol Merkezi aktivasyonu dahili Bluetooth modülü (JDY-23) üzerinden yapılır:
 *    PCC "Z#" (seri numarası), "K?#" (token var mı) ve "K<token>#" (token'ı kaydet) gönderir,
 *    yanıtlar da '#' ile biter. Bu yazılım yüklüyken ayrı aktivasyon yazılımı gerekmez.
 * 5. RGB LED durumları: turuncu = ESP-01 kurulum modunda, yeşil flaş = iot.pinoo.io'ya bağlandı,
 *    kırmızı flaş = bağlantı reddedildi/koptu, mor = ESP-01'de token yok (kart aktive edilmemiş).
 * 
 * IMPORTANT :
 * Quand tu téléverses ce code sur la Pinoo Moto, il faut RETIRER TEMPORAIREMENT le module ESP-01 de son support !
 * Une fois le téléversement terminé, remets l'ESP-01 à sa place.
 * 
 * @author Pinoo Robotics
 */

#include <Pinoo.h>
#include <EEPROM.h>
#include <avr/boot.h>

// =============================================================================
// DÉFINITIONS DU MATÉRIEL ET DES COMPOSANTS
// =============================================================================

// LDR (capteur de lumière) branché sur le port 3
Pinoo_Ldr ldr(DOOR3);

// Buzzer passif intégré de la Pinoo Moto (broche 8)
Pinoo_Buzzer buzzer(PINOO_MOTO_INTERNAL_BUZZER);

// LED RVB intégrée de la Pinoo Moto (broche 9)
Pinoo_RgbLed rgb(PINOO_MOTO_INTERNAL_RGB, 2);

// Moteur 1 (pour commander le moteur DC)
Pinoo_DcMotor motor1(MOTOR1);

// État des dernières commandes (pour répondre aux demandes "get" de ThingsBoard)
// Last commanded state (used to answer ThingsBoard "get" requests)
int  motorSpeed = 0;        // -255 .. 255
bool buzzerOn   = false;
bool ledOn      = false;

// Période d'envoi de la télémétrie (ms)
const unsigned long TELEMETRY_INTERVAL = 3000;
unsigned long lastTelemetryTime = 0;

// =============================================================================
// GESTIONNAIRE DES COMMANDES RPC (CONTRÔLE À DISTANCE) (RPC DISPATCHER)
// =============================================================================
/**
 * Les commandes RPC qui viennent de la plateforme ThingsBoard sont traitées ici.
 * Quand tu veux ajouter un nouveau contrôle (ex. : servo, autres moteurs),
 * il suffit d'ajouter un nouveau "else if" dans cette fonction !
 */
bool handleRpc(String requestId, String method, String params) {
  bool handled = false;  // La commande a-t-elle été reconnue et appliquée ? / Was the command recognised and applied?
  bool resetRequested = false;
  String reply = "";     // Si vide, renvoie {"status":"ok"} / {"status":"error"} / empty -> status JSON

  // 1. Contrôle de la vitesse et du sens du moteur DC
  // Exemple d'appel ThingsBoard : method = "setMotor", params = 150 (entre -255 et 255)
  if (method.equalsIgnoreCase("setMotor") || method.equalsIgnoreCase("motorSpeed")) {
    int speed = params.toInt();
    motor1.setSpeed(speed);
    motorSpeed = constrain(speed, -255, 255);
    handled = true;
  }
  // 2. Arrêt du moteur
  else if (method.equalsIgnoreCase("stopMotor")) {
    motor1.stop();
    motorSpeed = 0;
    handled = true;
  }
  // 3. Contrôle du buzzer (marche/arrêt ou fréquence)
  // Exemple : method = "setBuzzer", params = true / false / 1 / 0 / 1500
  else if (method.equalsIgnoreCase("setBuzzer")) {
    if (params == "true" || params == "1") {
      buzzer.playTone(1000); // Produire un son de 1000 Hz
      buzzerOn = true;
    } else if (params == "false" || params == "0") {
      buzzer.stop();
      buzzerOn = false;
    } else {
      // Si une fréquence numérique est donnée, jouer ce son
      int freq = params.toInt();
      if (freq > 0) { buzzer.playTone(freq); buzzerOn = true; }
      else { buzzer.stop(); buzzerOn = false; }
    }
    handled = true;
  }
  // 4. Contrôle de la couleur de la LED RVB intégrée
  else if (method.equalsIgnoreCase("setLed")) {
    if (params == "true" || params == "1") {
      rgb.setColorAll(0, 255, 0); // Vert
      ledOn = true;
      handled = true;
    } else if (params == "false" || params == "0") {
      rgb.clear();
      ledOn = false;
      handled = true;
    } else if (params.equalsIgnoreCase("red") || params.equalsIgnoreCase("kirmizi")) {
      rgb.setColorAll(255, 0, 0);
      ledOn = true;
      handled = true;
    } else if (params.equalsIgnoreCase("blue") || params.equalsIgnoreCase("mavi")) {
      rgb.setColorAll(0, 0, 255);
      ledOn = true;
      handled = true;
    }
  }
  // 5. Réinitialisation à distance des réglages Wi-Fi / jeton (passage en mode provisioning)
  else if (method.equalsIgnoreCase("resetWifi")) {
    // Envoyer d'abord la réponse, puis réinitialiser (l'ESP-01 redémarre à la réinitialisation, la réponse ne doit pas se perdre)
    // Send the reply first, then reset (the ESP-01 restarts on reset)
    resetRequested = true;
    handled = true;
  }
  // 6. Demandes d'état (pour le champ "Get value method" des widgets ThingsBoard)
  //    Le widget interrupteur/bouton demande la valeur actuelle au démarrage. La réponse est une valeur simple.
  else if (method.equalsIgnoreCase("getMotor")) {
    reply = String(motorSpeed);
    handled = true;
  }
  else if (method.equalsIgnoreCase("getBuzzer")) {
    reply = buzzerOn ? "true" : "false";
    handled = true;
  }
  else if (method.equalsIgnoreCase("getLed")) {
    reply = ledOn ? "true" : "false";
    handled = true;
  }
  else if (method.equalsIgnoreCase("getLight")) {
    reply = String(ldr.getLightPercentage());
    handled = true;
  }

  // Renvoyer la réponse RPC (Response) à ThingsBoard
  // Format : RPC_RESP:<requestId>:<payload>
  // Si la commande n'est pas reconnue, on renvoie "error" pour que ThingsBoard voie l'erreur.
  if (requestId.length() > 0) {
    Serial.print("RPC_RESP:");
    Serial.print(requestId);
    Serial.print(":");
    if (reply.length() > 0) {
      Serial.println(reply);
    } else {
      Serial.println(handled ? "{\"status\":\"ok\"}" : "{\"status\":\"error\"}");
    }
  }

  if (resetRequested) {
    Serial.flush();
    delay(300);
    Serial.println("SYS:RESET_WIFI");
    rgb.setColorAll(0, 0, 255);
  }
  return handled;
}

// =============================================================================
// LECTEUR DE VALEURS JSON (JSON VALUE READER)
// =============================================================================
/**
 * Renvoie la valeur de la clé demandée dans une ligne comme {"method":"setMotor","params":180}.
 * - L'ordre des champs n'a pas d'importance ("params" peut venir avant "method").
 * - Lit les nombres, true/false et les textes (les guillemets sont retirés).
 * - Renvoie un objet ou un tableau imbriqué sous forme de texte brut (comme {r:255,g:0}).
 * Reads the value of a key from a one-line JSON object. Key order does not matter.
 */
String jsonValue(const String& payload, const char* key) {
  char needle[24];
  snprintf(needle, sizeof(needle), "\"%s\":", key);

  int i = payload.indexOf(needle);
  if (i == -1) return "";
  i += strlen(needle);
  while (i < (int)payload.length() && payload[i] == ' ') i++;

  int depth = 0;
  bool inString = false;
  int j = i;
  for (; j < (int)payload.length(); j++) {
    char c = payload[j];
    if (c == '"') inString = !inString;
    if (inString) continue;
    if (c == '{' || c == '[') depth++;
    else if (c == '}' || c == ']') {
      if (depth == 0) break;  // Fin de l'objet extérieur / end of the outer object
      depth--;
    }
    else if (c == ',' && depth == 0) break;
  }

  String value = payload.substring(i, j);
  value.replace("\"", "");
  value.trim();
  return value;
}

// =============================================================================
// JETON D'ACTIVATION
// =============================================================================
// L'activation du Pinoo Control Center enregistre le jeton à la fin de l'EEPROM :
// 956-957 marqueur 'P','T', 958 longueur, jeton à partir de 959.
const int TOKEN_ADRES = 956;

String aktivasyonToken() {
  if (EEPROM.read(TOKEN_ADRES) != 'P' || EEPROM.read(TOKEN_ADRES + 1) != 'T') return "";
  uint8_t n = EEPROM.read(TOKEN_ADRES + 2);
  if (n == 0 || n > 64) return "";
  String t;
  for (uint8_t i = 0; i < n; i++) t += (char)EEPROM.read(TOKEN_ADRES + 3 + i);
  return t;
}

// Numéro de série pour l'activation (PCC) : ligne de signature de l'ATmega328P, 18 hex.
String seriNumarasi() {
  String s;
  for (uint8_t i = 0; i < 10; i++) {
    if (i == 6) continue;  // 0x14 est ignoré
    uint8_t b = boot_signature_byte_get(0x0E + i);
    if (b < 0x10) s += '0';
    s += String(b, HEX);
  }
  s.toUpperCase();
  return s;
}

bool tokenKaydet(const String& t) {
  if (t.length() == 0 || t.length() > 64) return false;
  EEPROM.update(TOKEN_ADRES, 'P');
  EEPROM.update(TOKEN_ADRES + 1, 'T');
  EEPROM.update(TOKEN_ADRES + 2, (uint8_t)t.length());
  for (uint8_t i = 0; i < t.length(); i++) EEPROM.update(TOKEN_ADRES + 3 + i, t[i]);
  return aktivasyonToken() == t;
}

// Donne le jeton à l'ESP-01 (n'envoie rien si la carte n'a pas de jeton).
void tokenGonder() {
  String t = aktivasyonToken();
  if (t.length() == 0) return;
  Serial.print("SYS:TOKEN:");
  Serial.println(t);
}

// =============================================================================
// ANALYSEUR DES DONNÉES SÉRIE REÇUES (PARSER)
// =============================================================================
void processIncomingSerial(String line) {
  // Commandes d'activation PCC via le Bluetooth intégré (JDY-23) : Z#, K?#, K<token>#
  if (line.endsWith("#")) {
    String k = line.substring(0, line.length() - 1);
    if (k == "Z") {
      Serial.println("Z" + seriNumarasi() + "#");
    } else if (k == "K?") {
      Serial.println(aktivasyonToken().length() > 0 ? "K1#" : "K0#");
    } else if (k.length() > 1 && k[0] == 'K') {
      bool ok = tokenKaydet(k.substring(1));
      Serial.println(ok ? "KOK#" : "KERR#");
      if (ok) tokenGonder();  // l'ESP-01 se connecte tout de suite avec le nouveau jeton
    }
    return;
  }
  // Format : RPC:<requestId>:<json_payload>
  // Ex. : RPC:1:{"method":"setMotor","params":180}
  if (line.startsWith("RPC:")) {
    int firstColon = line.indexOf(':');
    int secondColon = line.indexOf(':', firstColon + 1);

    if (secondColon != -1) {
      String requestId = line.substring(firstColon + 1, secondColon);
      String payload = line.substring(secondColon + 1);

      // Extraire la méthode et le paramètre du JSON (l'ordre des champs n'a pas d'importance)
      String method = jsonValue(payload, "method");
      String params = jsonValue(payload, "params");

      if (method.length() > 0) {
        handleRpc(requestId, method, params);
      }
    }
  }
  // ESP-01 açıldı, Wi-Fi'ye bağlandı ya da token istiyor: aktivasyon token'ını ver
  // ESP-01 started, joined Wi-Fi or needs a token: hand over the activation token
  else if (line == "[PINOO_MOTO_ESP01_SMARTPROV_START]" ||
           line == "[STATUS:WIFI_CONNECTED]" ||
           line == "[ERROR:TB_TOKEN_EMPTY]") {
    tokenGonder();
    // Kartta da token yoksa mor yak: kart henüz aktive edilmemiş
    if (line == "[ERROR:TB_TOKEN_EMPTY]" && aktivasyonToken().length() == 0) rgb.setColorAll(120, 0, 255);
  }
  // Messages d'état de l'ESP-01
  else if (line == "[STATUS:SETUP_MODE]") {
    // L'ESP-01 est en mode configuration (AP ouvert) ; on prévient l'utilisateur en mettant la LED RVB en orange
    // (sur une NeoPixel, au-dessus de 100 la composante verte tire vers le jaune, d'où 40)
    rgb.setColorAll(255, 40, 0);
  }
  else if (line == "[STATUS:TB_CONNECTED]") {
    // Connexion à ThingsBoard réussie ; flash vert
    rgb.setColorAll(0, 255, 0);
    delay(200);
    rgb.clear();
  }
  else if (line.startsWith("[ERROR:TB_CONNECT_FAILED")) {
    // Sunucu bağlantıyı reddetti (yanlış/eski token ya da ağ sorunu); kırmızı flaş
    rgb.setColorAll(255, 0, 0);
    delay(200);
    rgb.clear();
  }
  else if (line == "[STATUS:TB_DISCONNECTED]") {
    // Connexion perdue ; flash rouge
    rgb.setColorAll(255, 0, 0);
    delay(200);
    rgb.clear();
  }
}

// =============================================================================
// SETUP
// =============================================================================
void setup() {
  // Communication avec l'ESP-01 (9600 bauds)
  Serial.begin(9600);

  // Démarrer le matériel
  ldr.begin();
  buzzer.begin();
  rgb.begin();
  rgb.setBrightness(40);
  rgb.clear();
  motor1.begin();

  // Effet lumineux au démarrage (bleu)
  rgb.setColorAll(0, 0, 255);
  delay(400);
  rgb.clear();

  // ESP-01 Pinoo Moto'dan önce açılmış olabilir; token'ı bir kez de burada ver
  // The ESP-01 may have started first; hand over the token once here as well
  tokenGonder();
}

// =============================================================================
// LOOP
// =============================================================================
void loop() {
  // 1. ENVOI DE LA TÉLÉMÉTRIE (envoyer les données des capteurs à ThingsBoard)
  unsigned long currentMillis = millis();
  if (currentMillis - lastTelemetryTime >= TELEMETRY_INTERVAL) {
    lastTelemetryTime = currentMillis;

    int lightPercentage = ldr.getLightPercentage();

    // Envoyer la donnée à l'ESP-01 sous forme de ligne JSON standard
    // L'ESP-01 publie directement cette ligne sur le sujet de télémétrie de ThingsBoard.
    Serial.print("{\"light\":");
    Serial.print(lightPercentage);
    Serial.println("}");
  }

  // 2. ÉCOUTER LES COMMANDES REÇUES (RPC ThingsBoard -> ESP-01 -> Pinoo Moto)
  while (Serial.available()) {
    String line = Serial.readStringUntil('\n');
    line.trim();
    if (line.length() > 0) {
      processIncomingSerial(line);
    }
  }
}
```

### Commandes RPC prises en charge

| Method                          | `params`                                                                             | Que fait-elle ?                                                                    | Réponse                                                     |
| ------------------------------- | ------------------------------------------------------------------------------------ | ---------------------------------------------------------------------------------- | ----------------------------------------------------------- |
| `setMotor` (ou `motorSpeed`)    | `-255` … `255`                                                                       | Règle la vitesse et le sens de `MOTOR1`.                                           | `{"status":"ok"}`                                           |
| `stopMotor`                     | inutile                                                                              | Arrête `MOTOR1`.                                                                   | `{"status":"ok"}`                                           |
| `setBuzzer`                     | `true` / `1` (1000 Hz), `false` / `0` (arrêt) ou une fréquence (Hz)                  | Fait sonner ou taire le buzzer intégré.                                            | `{"status":"ok"}`                                           |
| `setLed`                        | `true` / `1` (vert), `false` / `0` (éteint), `red` / `kirmizi`, `blue` / `mavi`      | Règle la couleur de la LED RVB intégrée.                                           | `{"status":"ok"}`. Couleur inconnue : `{"status":"error"}`  |
| `resetWifi`                     | inutile                                                                              | Efface les réglages Wi-Fi et le jeton de l'ESP-01, puis le passe en mode configuration. | `{"status":"ok"}`                                       |
| `getMotor`                      | inutile                                                                              | Renvoie la dernière vitesse de moteur demandée.                                    | Un nombre, ex. `120`                                        |
| `getBuzzer`                     | inutile                                                                              | Le buzzer est-il allumé ?                                                          | `true` / `false`                                            |
| `getLed`                        | inutile                                                                              | La LED RVB est-elle allumée ?                                                      | `true` / `false`                                            |
| `getLight`                      | inutile                                                                              | Lit le pourcentage de lumière (LDR) en direct.                                     | Un nombre, ex. `82`                                         |
| (un autre nom)                  |                                                                                      | Ne fait rien.                                                                      | `{"status":"error"}`                                        |

!!! info "Info"

    Les widgets interrupteur et Knob demandent la valeur actuelle à l'ouverture. Dans les réglages du widget, écris `getBuzzer` (interrupteur) ou `getMotor` (curseur) dans le champ **Get value method**. Si tu le laisses vide, le widget appelle `getValue` ; comme la carte ne connaît pas cette commande, elle renvoie `{"status":"error"}` et le widget peut afficher un délai dépassé. Pour ajouter un nouveau contrôle (par exemple un servo), il suffit d'ajouter un `else if` dans la fonction `handleRpc()` du code. Les commandes inconnues renvoient `{"status":"error"}`, ce qui fait apparaître l'erreur sur le tableau de bord.

***

## 3. Créer un tableau de bord sur iot.pinoo.io

Créons un tableau de bord (Dashboard) pour suivre en direct les données qui viennent de la Pinoo Moto :

1. Connecte-toi à ton compte sur [iot.pinoo.io](https://iot.pinoo.io).
2. Dans le menu de gauche, clique sur l'onglet **Tableaux de bord (Dashboards)**.
3. Clique sur l'icône **+** en haut à droite et choisis **Créer un nouveau tableau de bord** (**Create new dashboard**).
4. Écris `Tableau de bord Pinoo Moto` dans le champ du titre et appuie sur le bouton **Ajouter** (**Add**).
5. Ouvre le tableau de bord que tu as créé et clique sur l'icône orange **Crayon (Modifier)** en bas à droite.

***

## 4. Étapes pour ajouter des widgets

!!! warning "Attention"

    Vérifie que tu as bien choisi **l'appareil Pinoo Moto** dans le champ **Appareil cible (Target device)** de chaque widget. Si un autre appareil est choisi (par exemple un appareil ESP32), les commandes vont vers cet appareil, la Moto ne répond pas et le widget affiche l'erreur « La requête a expiré » (Request timeout).

### Widget 1 : jauge / gauge (niveau de lumière en direct)

1. Clique sur le bouton **Ajouter un nouveau widget** (**Add new widget**).
2. **Choisir une collection :** choisis `Analog gauges` ou `Digital gauges`.
3. Clique sur le modèle de jauge qui te plaît.
4. **Source de données :** Appareil -> choisis ton appareil -> clé client/télémétrie : `light`. Unité : `%` (Min : 0, Max : 100).
5. Appuie sur le bouton **Ajouter** (**Add**).

### Widget 2 : graphique en courbe de série temporelle (historique de la lumière)

1. Clique sur le bouton **Ajouter un nouveau widget** (**Add new widget**).
2. **Choisir une collection :** choisis `Timeseries` -> le modèle **Timeseries Line Chart**.
3. Comme source de données, associe ton appareil et la clé `light`.
4. Regarde en direct le graphique des changements des dernières minutes.

### Widget 3 : allumer/éteindre le buzzer à distance (Switch Control)

1. Clique sur le bouton **Ajouter un nouveau widget** (**Add new widget**).
2. **Choisir une collection :** choisis `Control widgets` -> **Switch Control** (interrupteur marche/arrêt).
3. **Appareil cible :** choisis ton appareil Pinoo Moto.
4. **Réglages RPC :**
   * **Set value method:** `setBuzzer`
   * **Get value method:** `getBuzzer` (ne le laisse pas vide, sinon le widget affiche un délai dépassé)
5. Appuie sur le bouton **Ajouter** (**Add**).

### Widget 4 : curseur de vitesse du moteur à distance (Knob / Slider)

1. Clique sur le bouton **Ajouter un nouveau widget** (**Add new widget**).
2. **Choisir une collection :** choisis `Control widgets` -> **Knob Control** ou **Slider**.
3. **Réglages RPC :**
   * **Set value method:** `setMotor`
   * **Get value method:** `getMotor`
   * **Minimum :** `-255` (pleine vitesse en arrière) | **Maximum :** `255` (pleine vitesse en avant)
4. Enregistre. Tu peux maintenant régler la vitesse du moteur en direct depuis l'écran !

### Widget 5 (facultatif) : RPC Debug Terminal

Pour essayer les commandes sans configurer de widget, tu peux ajouter un **RPC debug terminal** depuis **Control widgets**. Choisis la Pinoo Moto comme appareil cible et écris les commandes sous cette forme : `<method> <params>`. Exemples :

```
setMotor 120
getMotor
resetWifi
```

Si tu écris par exemple `setMotor params 120`, c'est le texte `params` qui est envoyé comme paramètre. Écris seulement la méthode et la valeur.

***

## 5. Test en direct et vérification

1. Mets ta carte Pinoo Moto sous tension.
2. En quelques secondes, le module ESP-01 se connecte à ton réseau Wi-Fi et au serveur **iot.pinoo.io** (quand la connexion est établie, la LED RVB de la Pinoo Moto clignote brièvement en vert).
3. Ouvre ton **Tableau de bord Pinoo Moto** sur ton ordinateur ou ton téléphone.
4. **Niveau de lumière :** fais de l'ombre sur la LDR et regarde la valeur baisser sur la jauge et sur le graphique.
5. **Buzzer :** active l'interrupteur et vérifie que le buzzer intégré sonne.
6. **Moteur :** bouge le curseur et observe le moteur DC branché sur la voie Moteur 1 accélérer et changer de sens.

***

## 6. Guide de dépannage

| Problème                                                       | Cause possible                                                                | Solution                                                                                                                                   |
| -------------------------------------------------------------- | ----------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------ |
| **Erreur au téléversement du code sur la Pinoo Moto (`stk500`)** | L'ESP-01 est branché dans son support.                                      | Retire l'ESP-01 de son support, téléverse le code, puis remets-le.                                                                         |
| **La LED RVB de la Pinoo Moto est orange**                     | L'ESP-01 est en mode configuration (AP).                                      | Avec ton téléphone, connecte-toi au réseau Wi-Fi `Pinoo_Moto_IoT_XXXX` et enregistre les informations Wi-Fi et le jeton d'accès.           |
| **Les données ne se mettent pas à jour sur iot.pinoo.io**      | Le jeton est faux ou la connexion Internet est coupée.                        | Pour vérifier le jeton de l'appareil, rouvre le portail en maintenant GPIO0 appuyé 3 s ou en envoyant `SYS:RESET_WIFI` par le port série.  |
| **L'ESP-01 ne se connecte pas au Wi-Fi**                       | Il essaie de se connecter à un réseau 5 GHz.                                  | L'ESP-01 ne prend en charge que les réseaux Wi-Fi **2,4 GHz**. Connecte-le au réseau 2,4 GHz de ta box.                                    |
| **La télémétrie ne part pas, mais le Wi-Fi est connecté**      | Les vitesses du port série (bauds) ne correspondent pas.                      | Vérifie que les deux codes utilisent bien `Serial.begin(9600)`.                                                                            |
| **Le widget affiche « La requête a expiré »**                  | L'appareil cible du widget est faux ou **Get value method** est vide.         | Dans le widget, choisis la Pinoo Moto comme **Appareil cible** et écris `getBuzzer` / `getMotor` dans le champ **Get value method**.       |

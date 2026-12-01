---
icon: material/wifi
---

# Connectons Pinoo à Internet ! C'est quoi, le provisioning (connexion Wi-Fi) ?

## À quoi ressemblent les appareils IoT ? Imaginons d'abord...

Imagine un appareil…<br>
**Il écoute ce qui se passe autour de lui avec ses capteurs**,<br>
Mais...<br>
**il n'est pas connecté à Internet.**<br>
Autrement dit, il ressent des choses mais **ne peut les raconter à personne.**

C'est justement là qu'intervient le **provisioning**.

***

## C'est quoi, le provisioning ? (Configuration de l'appareil)

Le provisioning, c'est l'opération qui permet à un appareil IoT :

* de **se connecter à Internet**,
* d'**être enregistré pour son utilisateur**,
* et d'être dirigé vers le bon **serveur cloud (par exemple iot.pinoo.io)**.

C'est exactement comme :

> quand tu installes pour la première fois une montre connectée que tu viens d'acheter,<br>
> que tu l'associes à ton téléphone, que tu la connectes au Wi-Fi et que tu la relies à ton compte.

Eh bien, nous allons maintenant connecter **notre carte Pinoo ESP32** à notre propre réseau Internet<br>
et **la présenter à iot.pinoo.io.**

***

## Quel est notre objectif ?

Dans ce document :

nous allons **connecter notre carte Pinoo ESP32 à Internet**,<br>
créer un **appareil et un tableau de bord** sur iot.pinoo.io,<br>
et quand tout sera prêt, nous allons **commencer à envoyer des données** avec notre carte.

***

### 1. Créer un appareil sur iot.pinoo.io

1. Va sur le site iot.pinoo.io.
2. Une fois connecté, clique sur l'onglet **« Appareils »** (**Devices**).
3. Appuie sur le bouton **Ajouter un appareil** (**Add new device**).
4. Donne un nom à ton appareil. (Par exemple : « Carte du salon »)
5. Après l'enregistrement, il apparaîtra dans la liste des appareils.

!!! info "Info"

    Pour un guide détaillé sur la création d'un appareil, regarde le guide [Créer un appareil](../../iot/basics/iot-pinoo-io/devices.md).

Clique sur l'appareil, puis dans la page qui s'ouvre :<br>
appuie sur le bouton **« Copier le jeton d'accès »** (**Copy access token**).<br>
(C'est le « mot de passe » dont notre carte a besoin pour parler avec le cloud.)

![](../assets/image-56.png){ loading=lazy }
![](../assets/resim6.png){ loading=lazy }
***

### 2. Créer un tableau de bord

Le tableau de bord, c'est l'endroit où tu vois les données envoyées par l'appareil.

1. Sur iot.pinoo.io, va dans l'onglet **« Tableaux de bord »** (**Dashboards**).
2. Crée un nouveau tableau de bord (par exemple : « Suivi de la maison »).
3. Dans le tableau de bord, tu peux ajouter des composants comme des **jauges, des graphiques, des cases d'affichage**.
4. Tu peux relier chaque composant à certaines données des capteurs de ton appareil.

!!! info "Info"

    Pour un guide détaillé sur la création d'un tableau de bord, regarde le guide [Créer un tableau de bord](../../iot/basics/iot-pinoo-io/dashboards.md).

***

### 3. Télécharger la bibliothèque nécessaire et préparer l'Arduino IDE

#### Bibliothèque : WiFiManager

[https://drive.google.com/file/d/1xC-OsbrNNksAdynaH2v_eg3mHDbrV-sh/view?usp=sharing](https://drive.google.com/file/d/1xC-OsbrNNksAdynaH2v_eg3mHDbrV-sh/view?usp=sharing)

> WiFiManager te permet de **configurer facilement le Wi-Fi de la carte avec ton téléphone**.

1. Télécharge le fichier **WiFiManager-2.0.1.7.zip** depuis le lien ci-dessus.
2. Ouvre l'Arduino IDE.
3. Dans le menu, choisis **Croquis → Inclure une bibliothèque → Ajouter la bibliothèque .ZIP** (**Sketch → Include Library → Add .ZIP Library**).
4. Choisis le fichier .zip que tu as téléchargé et ajoute-le.

Maintenant, l'Arduino IDE peut utiliser la bibliothèque WiFiManager.

## Installer la bibliothèque des cartes ESP32

```
https://espressif.github.io/arduino-esp32/package_esp32_index.json
```

***

```cpp
#include <WiFi.h>
#include <WiFiManager.h>
#include <EEPROM.h>
#include <Arduino_MQTT_Client.h>
#include <ThingsBoard.h>

// Réglages Wi-Fi et ThingsBoard
constexpr char TOKEN[] = "token";
constexpr char THINGSBOARD_SERVER[] = "iot.pinoo.io";
constexpr uint16_t THINGSBOARD_PORT = 1883U;
constexpr uint32_t MAX_MESSAGE_SIZE = 1024U;
constexpr uint32_t SERIAL_DEBUG_BAUD = 115200U;

// Broches du matériel
#define ROLE_PIN 16
#define MOTION_PIN 17
#define LDR_PIN 36

int ldrValue = 0;
int ldrPercentage = 0;

// Objets de connexion
WiFiClient wifiClient;
Arduino_MQTT_Client mqttClient(wifiClient);
ThingsBoardSized<32> tb(mqttClient, MAX_MESSAGE_SIZE);

// Prototypes des fonctions
void setupWiFi();
bool reconnect();
RPC_Response roleKontrol(const RPC_Data &data);
void sendMotionToThingsBoard(bool hareketVar);
void isikSiddetiKontrol();
void sendDataToThingsBoard(float isikSiddeti);

// Définitions RPC
const std::array<RPC_Callback, 12U> callbacks = {
  RPC_Callback{ "roleKontrol", roleKontrol }
};

// Suivi du mouvement
bool previousMotionState = false;

void setup() {
  Serial.begin(SERIAL_DEBUG_BAUD);
  pinMode(ROLE_PIN, OUTPUT);
  pinMode(MOTION_PIN, INPUT);

  setupWiFi();

  analogReadResolution(10);

  // Connexion MQTT à ThingsBoard (avec nouvelles tentatives)
  int retry = 0;
  while (!tb.connect(THINGSBOARD_SERVER, TOKEN, THINGSBOARD_PORT) && retry < 5) {
    Serial.println("Connexion à ThingsBoard impossible. Nouvel essai...");
    delay(2000);
    retry++;
  }
  if (retry == 5) {
    Serial.println("Échec de la connexion. Redémarrage de l'ESP...");
    delay(2000);
    ESP.restart();
  }

  // Abonnement RPC
  if (!tb.RPC_Subscribe(callbacks.cbegin(), callbacks.cend())) {
    Serial.println("Échec de l'abonnement RPC. Redémarrage de l'ESP...");
    delay(2000);
    ESP.restart();
  }

  Serial.println("Système prêt.");
}

void loop() {
  if (!reconnect()) {
    return;
  }

  // Contrôle du mouvement
  bool currentMotionState = digitalRead(MOTION_PIN);
  if (currentMotionState != previousMotionState) {
    previousMotionState = currentMotionState;
    sendMotionToThingsBoard(currentMotionState);
  }

  isikSiddetiKontrol();
  sendDataToThingsBoard(ldrValue);

  tb.loop();
  delay(100);
}

void setupWiFi() {
  Serial.println("Démarrage de l'association Wi-Fi...");
  WiFiManager wifiManager;
  wifiManager.setTimeout(180); // 3 minutes

  // À laisser en commentaire, sauf pour la première installation
  // wifiManager.resetSettings();

  if (!wifiManager.autoConnect("Pinoo-ESP32")) {
    Serial.println("Échec de la connexion Wi-Fi ! Redémarrage de l'ESP...");
    delay(3000);
    ESP.restart();
  }

  Serial.println("Connexion Wi-Fi réussie.");
  Serial.print("Adresse IP : ");
  Serial.println(WiFi.localIP());
}

bool reconnect() {
  if (WiFi.status() != WL_CONNECTED) {
    setupWiFi();
  }
  return WiFi.status() == WL_CONNECTED;
}

void isikSiddetiKontrol() {
  ldrValue = analogRead(LDR_PIN);
  ldrPercentage = map(ldrValue, 0, 1023, 0, 100);
  Serial.print("Niveau de lumière : ");
  Serial.println(ldrValue);
}

void sendDataToThingsBoard(float isikSiddeti) {
  String jsonData = "{\"isikSiddeti\":" + String(isikSiddeti) + "}";
  tb.sendTelemetryJson(jsonData.c_str());
  Serial.println("Donnée de lumière envoyée");
}

void sendMotionToThingsBoard(bool hareketVar) {
  String jsonData = "{\"hareketVar\":";
  jsonData += hareketVar ? "true" : "false";
  jsonData += "}";
  tb.sendTelemetryJson(jsonData.c_str());
  Serial.print("État du mouvement envoyé : ");
  Serial.println(hareketVar ? "Oui" : "Non");
}

RPC_Response roleKontrol(const RPC_Data &data) {
  int dataInt = data;
  digitalWrite(ROLE_PIN, dataInt == 1 ? HIGH : LOW);
  return RPC_Response("status", dataInt);
}

```

### 4. Colle l'exemple de code dans l'Arduino IDE

1. Prends l'exemple de code Arduino ci-dessus.
2. Colle-le dans l'Arduino IDE.
3. Dans le code, trouve cette ligne :

```cpp
constexpr char TOKEN[] = "token"; // jeton d'accès ThingsBoard
```

4. Remplace la partie `"token"` par le jeton d'accès que tu as copié sur l'écran de l'appareil dans iot.pinoo.io.

La carte est maintenant prête à communiquer avec iot.pinoo.io !

***

### 5. Branche la carte à l'ordinateur et téléverse le code

* Dans l'Arduino IDE, choisis le bon port
* Appuie sur le bouton **Téléverser** (**Upload**)
* Quand le code est bien téléversé, la carte passe en mode attente

***

### 6. Connecter l'appareil au Wi-Fi (c'est l'heure du provisioning !)

Maintenant, nous allons **présenter l'appareil à Internet pour la première fois.**

#### Les étapes :

1. Quand l'appareil s'allume, le texte **« Démarrage de l'association Wi-Fi... »** apparaît dans le Moniteur série (**Serial Monitor**).
2. Regarde la liste des réseaux Wi-Fi sur ton téléphone.<br>
   ➤ Tu verras un réseau qui commence par **« Pinoo... »**.
3. Connecte-toi à ce réseau.
4. Une page s'ouvrira automatiquement dans le navigateur de ton téléphone.<br>
   (Si elle ne s'ouvre pas, va à l'adresse 192.168.4.1.)
![](../assets/screenshot-2025-07-03-14-59-33-026-com-google-android-captiveportallogin.jpg){ width="188" loading=lazy }
Appuie sur le bouton **Configure WiFi**. Pinoo va chercher les réseaux Wi-Fi. Choisis ton réseau, entre ton mot de passe et appuie sur le bouton de connexion.
![](../assets/screenshot-2025-07-03-14-59-55-920-com-google-android-captiveportallogin.jpg){ width="188" loading=lazy }
***

### Pourquoi le provisioning est important dans la vraie vie

Le provisioning, cela veut dire que l'appareil :

* **sait à qui il appartient**,
* **apprend à quel réseau se connecter**,
* et **apprend à envoyer ses données à la bonne plateforme**.

C'est comme un employé qui commence un nouveau travail :

* il reçoit un badge,
* il se connecte aux réseaux du bureau,
* on lui explique sa mission.

**L'appareil devient lui aussi « accepté » sur Internet.**

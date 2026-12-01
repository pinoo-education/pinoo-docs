---
icon: material/message-text
---

# Envoyons une notification sur le téléphone

## Projet : envoyer une notification sur le téléphone avec Pinoo

> **« Le capteur bouge → Pinoo le détecte → Une notification arrive sur ton téléphone »**

***

### Le but du projet

Dans ce projet :

✅ Nous allons brancher un **capteur d'inclinaison** (capteur de secousse) sur la carte Pinoo ESP32<br>
✅ Quand ce capteur **détecte un mouvement**,<br>
✅ notre carte enverra cette information à la plateforme **iot.pinoo.io**<br>
✅ Puis, depuis iot.pinoo.io, **nous enverrons une notification sur notre téléphone avec IFTTT**

***

### Matériel nécessaire

* 1 carte **Pinoo ESP32**
* 1 **capteur d'inclinaison** (un capteur qui réagit au mouvement)
* Des câbles de connexion
* Un ordinateur avec l'Arduino IDE installé
* Une connexion Wi-Fi qui fonctionne
* Un téléphone et un compte IFTTT Pro (avec l'application IFTTT installée sur le téléphone)

***

### 1. Où brancher le capteur d'inclinaison ?

Le capteur d'inclinaison détecte les secousses et les mouvements.<br>
Dans ce projet, le capteur sera branché sur le **port 1**.

#### Schéma de branchement :

![](../assets/sema-4.png){ width="375" loading=lazy }

***

### 2. Téléversons le code Arduino

Le code ci-dessous permet à la carte Pinoo :

* de se connecter au Wi-Fi
* de lire le signal qui vient du capteur d'inclinaison
* d'envoyer l'information à **iot.pinoo.io** quand un mouvement est détecté

**Remarque :** dans les trois lignes tout en haut du code, écris le nom de ton Wi-Fi, le mot de passe du Wi-Fi et le **TOKEN** de ton appareil sur iot.pinoo.io. Le code utilise le Pinoo SDK.

!!! warning "Avant de téléverser : Huge APP"
    Les bibliothèques Wi-Fi et iot.pinoo.io sont grandes, alors le code a du mal à tenir dans l'espace prévu par défaut. Dans l'Arduino IDE, ouvre le menu **Outils > Partition Scheme** (**Tools > Partition Scheme**) et choisis **Huge APP (3MB No OTA/1MB SPIFFS)**. Sinon, tu risques d'avoir l'erreur « Sketch too big ».

```arduino
#include <Pinoo.h>
#include <WiFi.h>
#include <Arduino_MQTT_Client.h>
#include <ThingsBoard.h>

// ---- Remplace ces trois lignes par tes propres informations ----
const char* WIFI_ADI   = "Nom de ton Wi-Fi";
const char* WIFI_SIFRE = "Mot de passe du Wi-Fi";
const char* TOKEN      = "Jeton de l'appareil";   // jeton d'accès de ton appareil sur iot.pinoo.io
// ---------------------------------------------------

const char* SUNUCU = "iot.pinoo.io";
const uint16_t PORT = 1883;

Pinoo_Tilt egimSensoru(DOOR1);  // Capteur d'inclinaison (tilt) sur le port 1

WiFiClient wifiIstemcisi;
Arduino_MQTT_Client mqttIstemcisi(wifiIstemcisi);
ThingsBoard tb(mqttIstemcisi);

bool oncekiHareket = false;

void wifiyeBaglan() {
  Serial.print("Connexion au Wi-Fi");
  WiFi.begin(WIFI_ADI, WIFI_SIFRE);
  while (WiFi.status() != WL_CONNECTED) {
    delay(500);
    Serial.print(".");
  }
  Serial.println(" connecté !");
}

bool sunucuyaBaglan() {
  Serial.println("Connexion à iot.pinoo.io...");
  if (!tb.connect(SUNUCU, TOKEN, PORT)) {
    Serial.println("Connexion impossible. Vérifie le TOKEN.");
    return false;
  }
  Serial.println("Connecté à iot.pinoo.io !");
  return true;
}

void setup() {
  Serial.begin(115200);
  egimSensoru.begin();
  wifiyeBaglan();
}

void loop() {
  // Si la connexion est coupée, se reconnecter
  if (WiFi.status() != WL_CONNECTED) {
    wifiyeBaglan();
    return;
  }
  if (!tb.connected() && !sunucuyaBaglan()) {
    delay(3000);
    return;
  }
  tb.loop();

  // Envoyer tout de suite quand l'état du mouvement change
  bool hareket = egimSensoru.isTilted();
  if (hareket != oncekiHareket) {
    oncekiHareket = hareket;
    tb.sendTelemetryData("hareketVar", hareket);
    Serial.print("État du mouvement envoyé : ");
    Serial.println(hareket ? "Oui" : "Non");
  }

  delay(50);
}
```

***

### 3. Créer une règle de notification dans IFTTT

1. Va sur [ifttt.com](https://ifttt.com) et connecte-toi. Installe aussi l'application **IFTTT** sur ton téléphone et connecte-toi avec le même compte.
2. Appuie sur le bouton **Create**.

#### If This : Webhooks

1. Clique sur **If This**, tape **Webhooks** dans la zone de recherche et choisis-le.
2. Choisis l'option **Receive a web request**.
3. Dans la case **Event Name**, écris `hareketVar` puis appuie sur **Create trigger**.

#### Then That : la notification

1. Clique sur **Then That**, tape **Notifications** dans la zone de recherche et choisis-le.
2. Choisis l'option **Send a notification from the IFTTT app**.
3. Dans la zone du message, écris : `Pinoo a détecté un mouvement !`
4. Appuie sur **Create action** → **Continue** → **Finish**.

!!! warning "Webhooks demande IFTTT Pro"
    IFTTT n'ouvre le service Webhooks qu'avec un abonnement Pro. C'est pourquoi ce projet a besoin d'un compte IFTTT Pro.

!!! note "Et les SMS ?"
    Le service SMS d'IFTTT ne fonctionne qu'avec des numéros des États-Unis et du Canada. Ailleurs, pour tes notifications, utilise plutôt le service e-mail (**Email**) ou **Telegram**.

#### Récupère ta clé IFTTT

1. Ouvre la page [ifttt.com/maker_webhooks](https://ifttt.com/maker_webhooks) et clique sur **Documentation** en haut à droite.
2. Copie la clé qui se trouve en haut de la page, à côté de **Your key is:**. Nous utiliserons cette clé à l'étape suivante.

***

### 4. Prévenir IFTTT depuis iot.pinoo.io

Quand il y a un mouvement, la carte envoie la donnée `hareketVar: true` à iot.pinoo.io. Maintenant, nous allons apprendre ceci à iot.pinoo.io : « Quand cette donnée arrive, appelle IFTTT. »

1. Sur iot.pinoo.io, va dans l'onglet **Rule Chains** (chaînes de règles) et ouvre la **Root Rule Chain**.
2. Dans la liste de gauche, fais glisser un nœud **script** (filter) sur l'écran. Appelle-le `Mouvement ?` et écris ceci à l'intérieur :

    ```javascript
    return msg.hareketVar == true;
    ```

3. Tire une flèche du nœud **Message Type Switch** vers ce nouveau nœud et choisis **Post telemetry** comme type de lien.
4. Dans la liste de gauche, fais glisser un nœud **rest api call** (external) et remplis-le comme ceci :
    * **Endpoint URL pattern** : `https://maker.ifttt.com/trigger/hareketVar/with/key/TA_CLE_IFTTT`
    * **Request method** : `POST`
5. Tire une flèche du nœud `Mouvement ?` vers ce nœud et choisis **True** comme type de lien.
6. Appuie sur la coche en bas à droite pour enregistrer la chaîne.

Maintenant, chaque fois que la carte détecte un mouvement, iot.pinoo.io déclenche l'événement `hareketVar` dans IFTTT. Et IFTTT envoie la notification sur ton téléphone.

***

### 5. Testons !

1. Téléverse le code sur ta carte.
2. Secoue ou penche doucement le capteur d'inclinaison.
3. Regarde le texte `État du mouvement envoyé : Oui` dans le Moniteur série (**Serial Monitor**).
4. En quelques secondes, la notification **Pinoo a détecté un mouvement !** arrive sur ton téléphone. 📩

***

### Sécurité et astuces

* Vérifie que tu as bien branché le capteur d'inclinaison (si le GND est mal branché, il ne fonctionne pas)
* Si la notification n'arrive pas, vérifie que l'application IFTTT a bien le droit d'envoyer des notifications sur ton téléphone
* Dans IFTTT, tu peux voir dans la partie **Activity** de l'applet si elle a été déclenchée ou non
* Ne partage ta clé IFTTT avec personne

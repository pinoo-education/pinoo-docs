---
icon: material/cloud-upload
---

# Affichons l'humidité du sol sur iot.pinoo.io

Dans ce document, nous allons afficher sur iot.pinoo.io les données qui viennent du capteur d'humidité du sol branché sur notre carte Pinoo.



## **C'est quoi, un capteur d'humidité du sol ?**

Un capteur d'humidité du sol est un appareil qui sert à mesurer le niveau d'humidité là où poussent les plantes. On l'utilise souvent pour le jardinage et l'agriculture. Il détecte la quantité d'eau dans la terre et donne cette information sous forme de signal numérique ou analogique. Cette donnée aide à savoir quand les plantes ont besoin d'être arrosées et à économiser l'eau. On peut facilement l'associer à des plateformes IoT comme la carte Pinoo, ce qui permet de surveiller et de contrôler à distance.



**Étape 1 : brancher le module**

Branchons le capteur d'humidité du sol sur le **port 9** de la Pinoo ESP32. (Le port 5, 8 ou 9 convient aussi ; dans ce cas, change `DOOR9` dans le code.)

!!! info "Le Pinoo SDK est nécessaire"
    Le code utilise le Pinoo SDK. S'il n'est pas installé, suis les étapes de la page [Installation de l'Arduino IDE](../quick-start/install.md).

**Étape 2 : téléverser le code**

Collons le code ci-dessous dans l'Arduino IDE. Dans les trois lignes tout en haut, écrivons le nom du Wi-Fi, le mot de passe du Wi-Fi et le **TOKEN** de ton appareil sur iot.pinoo.io. Ensuite, téléversons le code sur la carte.

!!! warning "Avant de téléverser : Huge APP"
    Les bibliothèques Wi-Fi et iot.pinoo.io sont grandes, alors le code a du mal à tenir dans l'espace prévu par défaut. Dans l'Arduino IDE, ouvre le menu **Outils > Partition Scheme** (**Tools > Partition Scheme**) et choisis **Huge APP (3MB No OTA/1MB SPIFFS)**. Sinon, tu risques d'avoir l'erreur « Sketch too big ».

La carte envoie la valeur mesurée à iot.pinoo.io toutes les 2 secondes. Le nom de la donnée envoyée (data key) est `toprakNem`. Nous utiliserons ce nom dans le tableau de bord.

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
const unsigned long GONDERME_ARALIGI = 2000;  // millisecondes

Pinoo_SoilMoisture nemSensoru(DOOR9);   // Capteur d'humidité du sol sur le port 9

WiFiClient wifiIstemcisi;
Arduino_MQTT_Client mqttIstemcisi(wifiIstemcisi);
ThingsBoard tb(mqttIstemcisi);

unsigned long sonGonderim = 0;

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
  nemSensoru.begin();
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

  // Mesurer et envoyer toutes les 2 secondes
  if (millis() - sonGonderim < GONDERME_ARALIGI) return;
  sonGonderim = millis();

  int toprakNem = nemSensoru.getMoisturePercentage();  // 0 = sec, 100 = très mouillé
  Serial.print("Humidité du sol (%) : ");
  Serial.println(toprakNem);
  tb.sendTelemetryData("toprakNem", toprakNem);
}
```

Si tu ouvres le Moniteur série (**Serial Monitor**) à **115200** bauds, tu peux voir les étapes de connexion et les valeurs mesurées.

**Étape 3 : afficher la valeur dans le tableau de bord**

Si tu ouvres le Moniteur série (**Serial Monitor**) à **115200** bauds, tu peux voir les étapes de connexion et les valeurs mesurées.

**Étape 3 : afficher la valeur dans le tableau de bord**

Appuyons sur le bouton « Edit Mode », puis sur le bouton « Add widget ». Dans la partie Cards, choisissons l'élément « Simple value and chart card ».

![](../assets/image-42.png){ width="224" loading=lazy }

![](../assets/image-43.png){ width="226" loading=lazy }

![](../assets/image-44.png){ loading=lazy }

Faisons les réglages. Puis appuyons sur le bouton « Ajouter » (« Add »).

Quand tu appuies sur Enregistrer (Save), si tu vois les valeurs en direct, c'est terminé !

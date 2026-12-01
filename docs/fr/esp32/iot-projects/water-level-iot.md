---
icon: material/cloud-upload
---

# Affichons le niveau d'eau sur iot.pinoo.io

Dans ce document, nous allons afficher sur iot.pinoo.io les données qui viennent du capteur de niveau d'eau branché sur notre carte Pinoo.



## **C'est quoi, un capteur de niveau d'eau ?**

Un capteur de niveau d'eau est un appareil qui sert à connaître la hauteur ou le volume d'un liquide. On l'utilise en général pour surveiller le niveau dans les réservoirs d'eau, les puits ou d'autres récipients. Ce capteur surveille le niveau du liquide en continu, ce qui te permet de contrôler des systèmes automatiquement quand c'est nécessaire. On peut l'associer à des microcontrôleurs comme Arduino et l'utiliser dans toutes sortes de projets IoT.



**Étape 1 : brancher le module**

Branchons le capteur de niveau d'eau sur le **port 8** de la Pinoo ESP32. (Le port 5, 8 ou 9 convient aussi ; dans ce cas, change `DOOR8` dans le code.)

!!! info "Le Pinoo SDK est nécessaire"
    Le code utilise le Pinoo SDK. S'il n'est pas installé, suis les étapes de la page [Installation de l'Arduino IDE](../quick-start/install.md).

**Étape 2 : téléverser le code**

Collons le code ci-dessous dans l'Arduino IDE. Dans les trois lignes tout en haut, écrivons le nom du Wi-Fi, le mot de passe du Wi-Fi et le **TOKEN** de ton appareil sur iot.pinoo.io. Ensuite, téléversons le code sur la carte.

!!! warning "Avant de téléverser : Huge APP"
    Les bibliothèques Wi-Fi et iot.pinoo.io sont grandes, alors le code a du mal à tenir dans l'espace prévu par défaut. Dans l'Arduino IDE, ouvre le menu **Outils > Partition Scheme** (**Tools > Partition Scheme**) et choisis **Huge APP (3MB No OTA/1MB SPIFFS)**. Sinon, tu risques d'avoir l'erreur « Sketch too big ».

La carte envoie la valeur mesurée à iot.pinoo.io toutes les 2 secondes. Le nom de la donnée envoyée (data key) est `suSeviyesi`. Nous utiliserons ce nom dans le tableau de bord.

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

Pinoo_WaterSensor suSensoru(DOOR8);   // Capteur de niveau d'eau sur le port 8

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
  suSensoru.begin();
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

  int suSeviyesi = map(suSensoru.readValue(), 0, 1023, 0, 100);  // convertir en pourcentage
  Serial.print("Niveau d'eau (%) : ");
  Serial.println(suSeviyesi);
  tb.sendTelemetryData("suSeviyesi", suSeviyesi);
}
```

Si tu ouvres le Moniteur série (**Serial Monitor**) à **115200** bauds, tu peux voir les étapes de connexion et les valeurs mesurées.

**Étape 3 : afficher la valeur dans le tableau de bord**

Si tu ouvres le Moniteur série (**Serial Monitor**) à **115200** bauds, tu peux voir les étapes de connexion et les valeurs mesurées.

**Étape 3 : afficher la valeur dans le tableau de bord**

Appuyons sur le bouton « Edit Mode », puis sur le bouton « Add widget ». Dans la partie Cards, choisissons l'élément « Simple value and chart card ».

![](../assets/image-42.png){ width="224" loading=lazy }

![](../assets/image-43.png){ width="226" loading=lazy }

![](../assets/image-46.png){ loading=lazy }

Faisons les réglages. Puis appuyons sur le bouton « Ajouter » (« Add »).

Quand tu appuies sur Enregistrer (Save), si tu vois les valeurs en direct, c'est terminé !

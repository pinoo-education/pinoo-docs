---
icon: material/cloud-upload
---

# Affichons la distance sur iot.pinoo.io

Dans ce document, nous allons afficher sur iot.pinoo.io les données du capteur de distance branché sur notre carte Pinoo.

## Qu'est-ce qu'un capteur de distance à ultrasons ?

Les capteurs de distance à ultrasons sont des appareils qui mesurent la distance jusqu'à un objet à l'aide d'ondes sonores. Leur principe : ils envoient des ondes sonores vers un objet et mesurent le moment où ces ondes reviennent après avoir rebondi sur lui. Le temps de retour des ondes sert à calculer la distance. Ces capteurs sont très utilisés en robotique, dans les systèmes d'automatisation et pour détecter des obstacles.



**Étape 1 : brancher le module**

Branchons le capteur de distance à ultrasons sur le **port 3** de la Pinoo ESP32. (Le port 3, 4 ou 8 convient aussi ; dans ce cas, change `DOOR3` dans le code.)

!!! info "Le Pinoo SDK est nécessaire"
    Le code utilise le Pinoo SDK. S'il n'est pas installé, suis les étapes de la page [Installer l'Arduino IDE](../quick-start/install.md).

**Étape 2 : téléverser le code**

Collons le code ci-dessous dans l'Arduino IDE. Sur les trois premières lignes, écrivons le nom de ton Wi-Fi, le mot de passe de ton Wi-Fi et le **TOKEN** de ton appareil sur iot.pinoo.io. Ensuite, téléversons le code sur la carte.

!!! warning "Avant de téléverser : Huge APP"
    Comme les bibliothèques Wi-Fi et iot.pinoo.io sont grandes, le code tient difficilement dans l'espace par défaut. Dans l'Arduino IDE, choisis l'option **Huge APP (3MB No OTA/1MB SPIFFS)** dans le menu **Outils > Partition Scheme** (**Tools > Partition Scheme**). Sinon, tu risques d'avoir l'erreur « Sketch too big ».

La carte envoie la valeur mesurée à iot.pinoo.io toutes les secondes. Le nom de la donnée envoyée (data key) est `mesafe`. Nous utiliserons ce nom dans le tableau de bord.

```arduino
#include <Pinoo.h>
#include <WiFi.h>
#include <Arduino_MQTT_Client.h>
#include <ThingsBoard.h>

// ---- Remplace ces trois lignes par tes propres informations ----
const char* WIFI_ADI   = "Nom de ton Wi-Fi";
const char* WIFI_SIFRE = "Mot de passe de ton Wi-Fi";
const char* TOKEN      = "Jeton de l'appareil";   // le jeton d'accès de ton appareil sur iot.pinoo.io
// ---------------------------------------------------

const char* SUNUCU = "iot.pinoo.io";
const uint16_t PORT = 1883;
const unsigned long GONDERME_ARALIGI = 1000;  // millisecondes

Pinoo_DistanceSensor mesafeSensoru(DOOR3);   // Capteur de distance sur le port 3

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
  mesafeSensoru.begin();
  wifiyeBaglan();
}

void loop() {
  // Si la connexion est perdue, se reconnecter
  if (WiFi.status() != WL_CONNECTED) {
    wifiyeBaglan();
    return;
  }
  if (!tb.connected() && !sunucuyaBaglan()) {
    delay(3000);
    return;
  }
  tb.loop();

  // Mesurer et envoyer toutes les secondes
  if (millis() - sonGonderim < GONDERME_ARALIGI) return;
  sonGonderim = millis();

  float mesafe = mesafeSensoru.getDistance();  // centimètres
  if (mesafe < 0) {
    Serial.println("Pas de mesure : aucun objet devant le capteur, ou il est trop loin.");
    return;
  }
  Serial.print("Distance : ");
  Serial.print(mesafe);
  Serial.println(" cm");
  tb.sendTelemetryData("mesafe", mesafe);
}
```

Si tu ouvres le **Moniteur série** (**Serial Monitor**) à **115200** bauds, tu peux voir les étapes de la connexion et les valeurs mesurées.

**Étape 3 : afficher la valeur dans le tableau de bord**

Si tu ouvres le Moniteur série à **115200** bauds, tu peux voir les étapes de la connexion et les valeurs mesurées.

**Étape 3 : afficher la valeur dans le tableau de bord**

Appuyons sur le bouton « Edit Mode », puis sur le bouton « Add widget ». Dans la partie Cards, choisissons l'élément « Simple value and chart card ».

![](../assets/image-35.png){ width="224" loading=lazy }

![](../assets/image-37.png){ width="226" loading=lazy }

Faisons les réglages. Ensuite, appuyons sur le bouton « Ajouter » (Add).

![](../assets/image-38.png){ loading=lazy }

Quand nous appuyons sur Enregistrer (Save), si tu vois les valeurs en direct, c'est terminé !

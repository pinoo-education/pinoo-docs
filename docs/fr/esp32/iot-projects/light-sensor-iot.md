---
icon: material/cloud-upload
---

# Affichons le niveau de lumière sur iot.pinoo.io

Dans ce document, nous allons afficher sur iot.pinoo.io les données du capteur d'intensité lumineuse LDR branché sur notre carte Pinoo.



## Qu'est-ce qu'un capteur LDR ?

Le capteur LDR (Light Dependent Resistor, ou photorésistance) est un composant électronique dont la résistance change selon l'intensité de la lumière. Quand la quantité de lumière qui l'éclaire augmente, sa résistance diminue ; quand elle diminue, sa résistance augmente. Grâce à cette propriété, les capteurs LDR sont idéaux pour détecter le niveau de lumière ambiante. On les utilise souvent dans les systèmes d'éclairage automatique, les appareils intelligents et de nombreuses applications de mesure.

**Étape 1 : brancher le module**

Branchons le capteur d'intensité lumineuse (LDR) sur le **port 5** de la Pinoo ESP32. (Le port 5, 8 ou 9 convient aussi ; dans ce cas, change `DOOR5` dans le code.)

!!! info "Le Pinoo SDK est nécessaire"
    Le code utilise le Pinoo SDK. S'il n'est pas installé, suis les étapes de la page [Installer l'Arduino IDE](../quick-start/install.md).

**Étape 2 : téléverser le code**

Collons le code ci-dessous dans l'Arduino IDE. Sur les trois premières lignes, écrivons le nom de ton Wi-Fi, le mot de passe de ton Wi-Fi et le **TOKEN** de ton appareil sur iot.pinoo.io. Ensuite, téléversons le code sur la carte.

!!! warning "Avant de téléverser : Huge APP"
    Comme les bibliothèques Wi-Fi et iot.pinoo.io sont grandes, le code tient difficilement dans l'espace par défaut. Dans l'Arduino IDE, choisis l'option **Huge APP (3MB No OTA/1MB SPIFFS)** dans le menu **Outils > Partition Scheme** (**Tools > Partition Scheme**). Sinon, tu risques d'avoir l'erreur « Sketch too big ».

La carte envoie la valeur mesurée à iot.pinoo.io toutes les 2 secondes. Le nom de la donnée envoyée (data key) est `isikSiddeti`. Nous utiliserons ce nom dans le tableau de bord.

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
const unsigned long GONDERME_ARALIGI = 2000;  // millisecondes

Pinoo_Ldr isikSensoru(DOOR5);   // Capteur de lumière sur le port 5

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
  isikSensoru.begin();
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

  // Mesurer et envoyer toutes les 2 secondes
  if (millis() - sonGonderim < GONDERME_ARALIGI) return;
  sonGonderim = millis();

  int isikSiddeti = isikSensoru.getLightPercentage();  // entre 0 et 100
  Serial.print("Intensité lumineuse : %");
  Serial.println(isikSiddeti);
  tb.sendTelemetryData("isikSiddeti", isikSiddeti);
}
```

Si tu ouvres le **Moniteur série** (**Serial Monitor**) à **115200** bauds, tu peux voir les étapes de la connexion et les valeurs mesurées.

**Étape 3 : afficher la valeur dans le tableau de bord**

Si tu ouvres le Moniteur série à **115200** bauds, tu peux voir les étapes de la connexion et les valeurs mesurées.

**Étape 3 : afficher la valeur dans le tableau de bord**

Appuyons sur le bouton « Edit Mode », puis sur le bouton « Add widget ». Dans la partie Cards, choisissons l'élément « Simple value and chart card ».

![](../assets/image-42.png){ width="224" loading=lazy }

![](../assets/image-43.png){ width="226" loading=lazy }

![](../assets/image-54.png){ loading=lazy }

Dans l'écran qui s'ouvre, choisis l'appareil que tu as créé, remplace « Data key » par « isikSiddeti » et appuie sur Ajouter (Add). Si tu veux, tu peux personnaliser la carte.

![](../assets/image-55.png){ loading=lazy }

Quand nous appuyons sur Enregistrer (Save), si tu vois les valeurs en direct, c'est terminé !

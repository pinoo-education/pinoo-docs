---
icon: material/cloud-upload
---

# Envoyons des données à iot.pinoo.io avec un bouton

Dans ce document, nous allons afficher sur iot.pinoo.io les données du bouton branché sur notre carte Pinoo.



## **Qu'est-ce qu'un bouton ?**

Un bouton est un interrupteur simple qui sert à faire passer ou à arrêter le courant dans un circuit électrique. En général, quand on appuie dessus, il relie deux points de contact et ferme ou ouvre ainsi le circuit. Les boutons, très utilisés dans les projets électroniques, permettent à l'utilisateur d'agir sur le circuit par un simple geste.

**Étape 1 : brancher le module**

Branchons le module bouton sur le **port 2** de la Pinoo ESP32. (N'importe quel port entre 1 et 9 convient aussi ; dans ce cas, change `DOOR2` dans le code.)

!!! info "Le Pinoo SDK est nécessaire"
    Le code utilise le Pinoo SDK. S'il n'est pas installé, suis les étapes de la page [Installer l'Arduino IDE](../quick-start/install.md).

**Étape 2 : téléverser le code**

Collons le code ci-dessous dans l'Arduino IDE. Sur les trois premières lignes, écrivons le nom de ton Wi-Fi, le mot de passe de ton Wi-Fi et le **TOKEN** de ton appareil sur iot.pinoo.io. Ensuite, téléversons le code sur la carte.

!!! warning "Avant de téléverser : Huge APP"
    Comme les bibliothèques Wi-Fi et iot.pinoo.io sont grandes, le code tient difficilement dans l'espace par défaut. Dans l'Arduino IDE, choisis l'option **Huge APP (3MB No OTA/1MB SPIFFS)** dans le menu **Outils > Partition Scheme** (**Tools > Partition Scheme**). Sinon, tu risques d'avoir l'erreur « Sketch too big ».

Chaque fois que l'état du bouton change (1 quand on appuie, 0 quand on relâche), il est envoyé à iot.pinoo.io. Le nom de la donnée envoyée (data key) est `butonStat`. Nous utiliserons ce nom dans le tableau de bord.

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

Pinoo_Button buton(DOOR2);   // Bouton sur le port 2

int oncekiDurum = -1;  // le dernier état envoyé du bouton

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
  buton.begin();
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

  // Envoyer tout de suite quand l'état du bouton change
  int butonStat = buton.isPressed() ? 1 : 0;  // 1 = appuyé, 0 = pas appuyé
  if (butonStat != oncekiDurum) {
    oncekiDurum = butonStat;
    Serial.print("Bouton : ");
    Serial.println(butonStat);
    tb.sendTelemetryData("butonStat", butonStat);
  }
  delay(20);
}
```

Si tu ouvres le **Moniteur série** (**Serial Monitor**) à **115200** bauds, tu peux voir les étapes de la connexion et les valeurs mesurées.

**Étape 3 : afficher la valeur dans le tableau de bord**

Si tu ouvres le Moniteur série à **115200** bauds, tu peux voir les étapes de la connexion et les valeurs mesurées.

**Étape 3 : afficher la valeur dans le tableau de bord**

Appuyons sur le bouton « Edit Mode », puis sur le bouton « Add widget ». Dans la partie Cards, choisissons l'élément « Simple value and chart card ».

![](../assets/image-35.png){ width="224" loading=lazy }

![](../assets/image-37.png){ width="226" loading=lazy }

![](../assets/image-40.png){ loading=lazy }

Faisons les réglages. Ensuite, appuyons sur le bouton « Ajouter » (Add).

Quand nous appuyons sur Enregistrer (Save), si tu vois les valeurs en direct, c'est terminé !

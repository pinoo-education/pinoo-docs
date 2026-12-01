---
icon: material/flower
---

# Prenons soin de notre plante avec Pinoo !

Ce document explique comment surveiller et contrôler une plante avec la carte Pinoo et plusieurs capteurs. Notre objectif est de rendre l'entretien et la surveillance de la plante plus faciles grâce à une plateforme IoT.

#### Le rôle des modules utilisés

* **LDR (port 5) :** sert à mesurer le niveau de lumière. Nous pouvons vérifier si la plante reçoit la lumière dont elle a besoin.
* **Relais (port 3) :** sert à ouvrir et fermer un circuit électrique. On peut l'utiliser pour contrôler la pompe à eau d'un système d'arrosage automatique.
* **Capteur de température et d'humidité DHT11 (port 2) :** mesure la température et l'humidité de l'air. Grâce à lui, tu peux faire les réglages nécessaires pour offrir à la plante les meilleures conditions pour pousser.

Avec les modules ci-dessus, tu peux surveiller et contrôler les besoins de base de la plante.

Créons un tableau de bord comme celui-ci sur iot.pinoo.io.

![](../assets/image-67.png){ loading=lazy }

Dans l'ordre,

ajoutons 1 Power button depuis l'onglet Buttons,

et 3 « Simple value and chart card » depuis l'onglet Cards.

Pour la carte Température,

![](../assets/image-68.png){ loading=lazy }

pour la carte Humidité,

![](../assets/image-69.png){ loading=lazy }

pour la carte Intensité lumineuse,

![](../assets/image-70.png){ loading=lazy }

et pour la carte Relais,

![](../assets/image-71.png){ loading=lazy }

faisons ces réglages.

Ensuite, collons le code ci-dessous dans l'Arduino IDE et remplissons le jeton d'accès de l'appareil et les informations du Wi-Fi.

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

// Modules
Pinoo_TempHumidity dht(DOOR2);  // Capteur de température et d'humidité sur le port 2
Pinoo_Led  role(DOOR3);         // Relais sur le port 3 (le relais s'allume et s'éteint comme une LED)
Pinoo_Ldr  isikSensoru(DOOR5);  // Capteur de lumière sur le port 5

WiFiClient wifiIstemcisi;
Arduino_MQTT_Client mqttIstemcisi(wifiIstemcisi);
ThingsBoard tb(mqttIstemcisi);

unsigned long sonGonderim = 0;

// Le bouton « Relais » du tableau de bord appelle cette fonction
RPC_Response roleKontrol(const RPC_Data &veri) {
  bool ac = veri.as<bool>();
  if (ac) role.turnOn(); else role.turnOff();
  Serial.println(ac ? "Relais allumé" : "Relais éteint");
  return RPC_Response("status", ac);
}

const std::array<RPC_Callback, 1U> komutlar = {
  RPC_Callback{ "roleKontrol", roleKontrol }
};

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
  tb.RPC_Subscribe(komutlar.cbegin(), komutlar.cend());  // écouter les commandes du tableau de bord
  Serial.println("Connecté à iot.pinoo.io !");
  return true;
}

void setup() {
  Serial.begin(115200);
  dht.begin();
  role.begin();
  isikSensoru.begin();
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

  // Mesurer les capteurs et envoyer toutes les 2 secondes
  if (millis() - sonGonderim >= 2000) {
    sonGonderim = millis();

    int isikSiddeti = isikSensoru.readValue();  // valeur brute entre 0 et 1023
    tb.sendTelemetryData("isikSiddeti", isikSiddeti);
    Serial.print("Lumière : ");
    Serial.print(isikSiddeti);

    if (dht.read()) {
      float sicaklik = dht.getTemperature();
      float nem = dht.getHumidity();
      tb.sendTelemetryData("sicaklik", sicaklik);
      tb.sendTelemetryData("nem", nem);
      Serial.print("   Température : ");
      Serial.print(sicaklik);
      Serial.print(" °C   Humidité (%) : ");
      Serial.print(nem);
    }
    Serial.println();
  }

  delay(50);
}
```

Téléversons notre code.

Une fois ton code téléversé, tu pourras lire la température, l'humidité et l'intensité lumineuse sur les graphiques, et faire marcher le relais avec le bouton.

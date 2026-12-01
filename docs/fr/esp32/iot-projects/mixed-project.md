---
icon: material/puzzle
---

# Faisons un projet mixte !

Avec ces modules, nous avons réuni et appliqué dans un projet mixte ce que nous avions appris jusqu'ici. En combinant les modules LED, LDR, relais et capteur d'inclinaison (tilt), nous avons construit un système de contrôle automatique basé sur les données des capteurs. Grâce à ce projet, nous avons mieux compris comment les modules fonctionnent ensemble et comment ils interagissent. Ce genre de réalisation nous a aidés à trouver des solutions pratiques pour des situations de la vie réelle.

#### Les modules utilisés et leur rôle

* **LED :** sert de voyant lumineux ; en général, elle s'allume ou s'éteint pour indiquer un état.
* **LDR :** un capteur qui mesure l'intensité de la lumière. Il détecte si la pièce est éclairée ou sombre et envoie un signal aux autres modules.
* **Relais :** il fonctionne comme un interrupteur qui commande de forts courants et permet d'allumer ou d'éteindre les appareils du système.
* **Capteur d'inclinaison (tilt) :** un capteur qui détecte une inclinaison ou un mouvement. Il repère quand un objet bouge ou change de position.

Le système formé par ces modules facilite le contrôle de différents appareils et lumières de la maison, permet d'économiser de l'énergie et rend la maison plus sûre.

D'abord, branchons sur notre carte les modules LED (port 1), LDR (port 5), relais (port 3) et capteur d'inclinaison (port 2), sur les ports indiqués.

Créons un tableau de bord sur iot.pinoo.io.

![](../assets/image-72.png){ loading=lazy }

Notre tableau de bord ressemblera à l'image.

Dans l'ordre,

ajoutons 2 « Power button » depuis l'onglet Buttons,

puis « Value and chart card » et « Simple value and chart card » depuis l'onglet Cards.

Nos réglages doivent être les suivants :

Pour le bouton de la LED,

![](../assets/image-62.png){ loading=lazy }

Pour le bouton du relais,

![](../assets/image-64.png){ loading=lazy }

Pour la carte d'intensité lumineuse,

![](../assets/image-65.png){ loading=lazy }

Pour la carte « Y a-t-il un mouvement ? »,

![](../assets/image-66.png){ loading=lazy }

faisons nos réglages.

Collons le code ci-dessous dans l'Arduino IDE, puis remplissons le jeton d'accès de l'appareil et les informations Wi-Fi.

!!! warning "Avant de téléverser : Huge APP"
    Comme les bibliothèques Wi-Fi et iot.pinoo.io sont grandes, le code tient difficilement dans l'espace par défaut. Dans l'Arduino IDE, choisis l'option **Huge APP (3MB No OTA/1MB SPIFFS)** dans le menu **Outils > Partition Scheme** (**Tools > Partition Scheme**). Sinon, tu risques d'avoir l'erreur « Sketch too big ».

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

// Modules
Pinoo_Led  led(DOOR1);          // LED sur le port 1
Pinoo_Tilt egimSensoru(DOOR2);  // Capteur d'inclinaison (tilt) sur le port 2
Pinoo_Led  role(DOOR3);         // Relais sur le port 3 (le relais s'allume et s'éteint comme une LED)
Pinoo_Ldr  isikSensoru(DOOR5);  // Capteur de lumière sur le port 5

WiFiClient wifiIstemcisi;
Arduino_MQTT_Client mqttIstemcisi(wifiIstemcisi);
ThingsBoard tb(mqttIstemcisi);

bool oncekiHareket = false;
unsigned long sonIsikGonderimi = 0;

// Le bouton « Relais » du tableau de bord appelle cette fonction
RPC_Response roleKontrol(const RPC_Data &veri) {
  bool ac = veri.as<bool>();
  if (ac) role.turnOn(); else role.turnOff();
  Serial.println(ac ? "Relais allumé" : "Relais éteint");
  return RPC_Response("status", ac);
}

// Le bouton « LED » du tableau de bord appelle cette fonction
RPC_Response ledKontrol(const RPC_Data &veri) {
  bool ac = veri.as<bool>();
  if (ac) led.turnOn(); else led.turnOff();
  Serial.println(ac ? "LED allumée" : "LED éteinte");
  return RPC_Response("ledStatus", ac);
}

const std::array<RPC_Callback, 2U> komutlar = {
  RPC_Callback{ "roleKontrol", roleKontrol },
  RPC_Callback{ "ledKontrol", ledKontrol }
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
  tb.RPC_Subscribe(komutlar.cbegin(), komutlar.cend());  // écouter les commandes envoyées par le tableau de bord
  Serial.println("Connecté à iot.pinoo.io !");
  return true;
}

void setup() {
  Serial.begin(115200);
  led.begin();
  egimSensoru.begin();
  role.begin();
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

  // Envoyer tout de suite quand l'état du mouvement change
  bool hareket = egimSensoru.isTilted();
  if (hareket != oncekiHareket) {
    oncekiHareket = hareket;
    tb.sendTelemetryData("hareketVar", hareket);
    Serial.println(hareket ? "Mouvement détecté" : "Pas de mouvement");
  }

  // Envoyer l'intensité lumineuse toutes les 2 secondes
  if (millis() - sonIsikGonderimi >= 2000) {
    sonIsikGonderimi = millis();
    int isikSiddeti = isikSensoru.readValue();  // valeur brute entre 0 et 1023
    tb.sendTelemetryData("isikSiddeti", isikSiddeti);
    Serial.print("Intensité lumineuse : ");
    Serial.println(isikSiddeti);
  }

  delay(50);
}
```

Téléversons le code.

Après avoir téléversé le code, tu peux tester ta domotique ;

- :material-arrow-right-circle: [Envoyons un message de Pinoo vers le téléphone !](phone-notifications.md)

en suivant les étapes de ce document, tu peux recevoir une notification sur ton téléphone quand un mouvement est détecté,

- :material-arrow-right-circle: [Disons « Hey Google, allume la lampe » ! Contrôler Pinoo avec l'Assistant Google](google-assistant.md)

et en suivant les étapes de ce document, tu peux contrôler ta carte Pinoo avec l'Assistant Google.

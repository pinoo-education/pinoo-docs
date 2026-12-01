---
icon: material/robot
---

# Une lumière qui dépend de la température ! Qu'est-ce que l'automatisation ? Comment la réaliser ?

Imagine que tu es en plein été, par une journée chaude. Ta chambre se réchauffe de plus en plus. Tu as oublié d'ouvrir la fenêtre ou d'allumer la climatisation. Mais un petit système dans la pièce mesure la température et agit en conséquence. Quand la température dépasse 30 degrés, il éteint les lumières pour t'aider à te rafraîchir. Quand la température baisse, il rallume les lumières. Sans que tu fasses quoi que ce soit, le système de ta chambre réfléchit et travaille à ta place. Voilà ce qu'est l'**automatisation** !

### Qu'est-ce que l'automatisation ?

L'automatisation, c'est un système qui fait un travail tout seul, quand certaines conditions sont remplies, sans que quelqu'un ait besoin de le surveiller tout le temps.

* Pas besoin d'intervention humaine.
* Le travail est fait plus vite, plus efficacement et sans erreur.
* Elle permet d'économiser de l'énergie.
* Elle fait gagner du temps et rend les choses plus faciles.

Dans cet article, nous allons construire un **système d'automatisation** avec la **carte Pinoo ESP32** et le **capteur de température et d'humidité**. Notre objectif : **si la température de la pièce dépasse 30 degrés, la lumière s'éteint ; si elle est en dessous de 30 degrés, la lumière s'allume.**

***

### Ce dont nous avons besoin

* **Carte Pinoo ESP32**
* **Module capteur de température et d'humidité (DHT11)**
* **Module LED**

Branchements :

* **Port 1** : capteur de température et d'humidité
* **Port 2** : module LED

***

### Téléverser le code sur notre carte

Collons le code ci-dessous dans l'Arduino IDE. Sur les trois premières lignes, écrivons le nom de ton Wi-Fi, le mot de passe de ton Wi-Fi et le **TOKEN** de ton appareil sur iot.pinoo.io. Le code utilise le Pinoo SDK : tu n'as pas besoin d'installer d'autre bibliothèque.

La carte envoie la température (`temperature`) et l'humidité (`humidity`) toutes les 5 secondes. La chaîne d'automatisation regarde la température et envoie la commande `setLight` à la carte ; la carte allume ou éteint alors la LED.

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
Pinoo_TempHumidity dht(DOOR1);  // Capteur de température et d'humidité sur le port 1
Pinoo_Led led(DOOR2);           // LED sur le port 2

WiFiClient wifiIstemcisi;
Arduino_MQTT_Client mqttIstemcisi(wifiIstemcisi);
ThingsBoard tb(mqttIstemcisi);

bool isikAcik = false;
unsigned long sonOlcum = 0;

// La chaîne de règles (automatisation) envoie cette commande selon la température :
// setLight(true) -> la LED s'allume, setLight(false) -> la LED s'éteint
RPC_Response setLight(const RPC_Data &veri) {
  isikAcik = veri.as<bool>();
  if (isikAcik) led.turnOn(); else led.turnOff();
  Serial.println(isikAcik ? "Automatisation : LED allumée" : "Automatisation : LED éteinte");
  tb.sendAttributeData("light", isikAcik);  // signaler l'état de la LED à la plateforme
  return RPC_Response("light", isikAcik);
}

const std::array<RPC_Callback, 1U> komutlar = {
  RPC_Callback{ "setLight", setLight }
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
  tb.RPC_Subscribe(komutlar.cbegin(), komutlar.cend());  // écouter les commandes envoyées par l'automatisation
  tb.sendAttributeData("light", isikAcik);
  Serial.println("Connecté à iot.pinoo.io !");
  return true;
}

void setup() {
  Serial.begin(115200);
  dht.begin();
  led.begin();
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

  // Envoyer la température et l'humidité toutes les 5 secondes
  if (millis() - sonOlcum >= 5000) {
    sonOlcum = millis();
    if (dht.read()) {
      float sicaklik = dht.getTemperature();
      float nem = dht.getHumidity();
      tb.sendTelemetryData("temperature", sicaklik);
      tb.sendTelemetryData("humidity", nem);
      Serial.print("Température : ");
      Serial.print(sicaklik);
      Serial.print(" °C   Humidité : %");
      Serial.println(nem);
    } else {
      Serial.println("Lecture du capteur impossible, vérifie le câble.");
    }
  }

  delay(20);
}
```

### Créer la chaîne d'automatisation sur iot.pinoo.io

1. Sur iot.pinoo.io, ouvre l'onglet **Rule Chains** (chaînes de règles).
2. Avec le bouton **+** en haut à droite, choisis l'option **Import rule chain**.

    ![](../assets/image.png){ loading=lazy }

3. Télécharge le fichier de la chaîne de règles depuis [ce lien](https://drive.google.com/file/d/1OKPF8rEis2X1jbxAbGlE8KG50An15FdP/view?usp=sharing).
4. Glisse-dépose le fichier téléchargé dans la fenêtre qui s'ouvre et appuie sur **Import**.

    ![](../assets/image-1.png){ width="461" loading=lazy }

5. Ta chaîne d'automatisation apparaît à l'écran. Si tu veux, tu peux la modifier à ton goût (par exemple changer la limite de 30 degrés).
6. Enregistre en appuyant sur la coche en bas à droite.

Pour finir, relie ta chaîne d'automatisation depuis la **Root Rule Chain** et enregistre de nouveau.

***

### Résultat

Notre système est prêt ! 🎉

* Si la température de la pièce **monte au-dessus de 30 degrés, la LED s'éteint.**
* Si la température de la pièce **descend en dessous de 30 degrés, la LED s'allume.**

Même si tu ne fais rien, la lumière fonctionne toute seule selon la température de la pièce. C'est exactement ça, la vraie automatisation !

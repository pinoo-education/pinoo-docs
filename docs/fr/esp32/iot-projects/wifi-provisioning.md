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

!!! tip "As-tu activé ta carte avec le Pinoo Control Center ?"

    L'[activation](activation.md) lie déjà la carte à ton compte iot.pinoo.io et crée l'appareil pour toi ; le jeton est aussi écrit dans la carte. Tu peux sauter cette étape et laisser la case du jeton vide sur la page de configuration à l'étape 5.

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

### 3. Ouvre l'exemple de code

Dans ce projet, **on n'écrit ni le nom du Wi-Fi, ni le mot de passe, ni le jeton dans le code**. La carte les apprend depuis ton téléphone au premier démarrage. C'est la bibliothèque **SmartProv** qui s'en charge ; les bibliothèques SmartProv et iot.pinoo.io (ThingsBoard) sont fournies avec le paquet **Pinoo ESP32 Boards**, tu n'as rien d'autre à installer.

1. Dans l'Arduino IDE, choisis **Pinoo ESP32** comme carte.
2. Ouvre l'exemple **Fichier > Exemples > Pinoo Modules > Pinoo_ESP32 > IoT_Provisioning** (**File > Examples > Pinoo Modules > Pinoo_ESP32 > IoT_Provisioning**).
3. Dans le menu **Outils > Partition Scheme** (**Tools > Partition Scheme**), choisis l'option **Huge APP (3MB No OTA/1MB SPIFFS)**.

Pour que tu t'y retrouves facilement, l'exemple est découpé en **trois parties**. Dans l'Arduino IDE, tu les vois comme des onglets séparés en haut de la fenêtre :

| Partie | Que fait-elle ? |
| --- | --- |
| `IoT_Provisioning.ino` | Le fichier principal. Il appelle les autres parties dans l'ordre. |
| `WifiKurulum` | Configure le Wi-Fi et le jeton depuis le téléphone (SmartProv). |
| `IotBaglanti` | Se connecte à iot.pinoo.io, envoie les données et reçoit les commandes du tableau de bord. |
| `Proje` | Les modules et ce qu'ils font. **Pour ton propre projet, il suffit de modifier ce fichier.** |

Branchements : le **capteur de lumière** se branche sur le **port 5** et le **module LED** sur le **port 1**. La carte envoie l'intensité lumineuse sous le nom `isikSiddeti` ; un bouton du tableau de bord allume et éteint la LED avec la commande `ledKontrol`.

??? tip "Si l'exemple n'est pas dans le menu"
    L'exemple est fourni avec la nouvelle version du paquet Pinoo ESP32 Boards. Si tu ne le vois pas dans le menu, mets le paquet à jour depuis le Gestionnaire de carte. Sinon, ouvre un nouveau croquis, crée les fichiers ci-dessous avec les mêmes noms grâce à **Nouvel onglet** (**New Tab**) dans le menu **⋮** en haut à droite, puis colle le code dedans.

=== "IoT_Provisioning.ino"

    ```arduino title="IoT_Provisioning.ino"
    /**
     * @file IoT_Provisioning.ino
     * @brief Pinoo ESP32 — configure le Wi-Fi depuis ton téléphone et connecte-toi à iot.pinoo.io.
     *
     * On N'ÉCRIT PAS le nom du Wi-Fi, le mot de passe ni le jeton dans le code. Au premier démarrage,
     * la carte ouvre un réseau Wi-Fi nommé "Pinoo_XXXX". Quand tu te connectes à ce réseau avec ton
     * téléphone, une page s'ouvre : tu y choisis ton Wi-Fi, tu tapes ton mot de passe et la clé
     * d'accès (jeton) de ton appareil sur iot.pinoo.io. La carte les garde en mémoire et se connecte
     * toute seule aux démarrages suivants.
     * Kartı Pinoo Kontrol Merkezi ile aktive ettiysen token zaten kartta kayıtlıdır: kurulum
     * sayfasında token kutusunu boş bırakabilirsin.
     *
     *
     * Cet exemple est découpé en trois parties (les onglets en haut de l'Arduino IDE) :
     *   - WifiKurulum : configuration du Wi-Fi et du jeton (SmartProv)
     *   - IotBaglanti : connexion à iot.pinoo.io, envoi des données, réception des commandes
     *   - Proje       : les modules et ce qu'ils font (modifie cette partie pour ton propre projet)
     *
     * Branchements :
     *   - Capteur de lumière (LDR) → Port 5  (envoyé à iot.pinoo.io sous le nom "isikSiddeti")
     *   - Module LED               → Port 1  (s'allume/s'éteint avec la commande "ledKontrol" d'iot.pinoo.io)
     *
     * La USER LED de la carte indique l'état de la configuration : clignotement rapide = mode
     * configuration, lent = connexion en cours, allumée en continu = connectée. Pour effacer le
     * Wi-Fi enregistré, maintiens le bouton BOOT appuyé 3 secondes pendant que la carte est connectée.
     *
     * Nécessaire : Outils > Partition Scheme > "Huge APP (3MB No OTA/1MB SPIFFS)".
     *
     * EN: Set up Wi-Fi from your phone (SmartProv captive portal) and connect to iot.pinoo.io.
     *     No credentials in the code. Split into WifiKurulum / IotBaglanti / Proje tabs.
     */

    #include <Pinoo.h>
    #include "WifiKurulum.h"
    #include "IotBaglanti.h"
    #include "Proje.h"

    void setup() {
      Serial.begin(115200);
      projeBaslat();       // prépare les modules
      wifiKurulumBaslat(); // lance la configuration Wi-Fi (ouvre le réseau "Pinoo_XXXX" si besoin)
    }

    void loop() {
      wifiKurulumGuncelle();  // page de configuration et connexion Wi-Fi

      if (!wifiBagliMi()) {
        return;  // sans Wi-Fi, on n'essaie pas de se connecter à iot.pinoo.io
      }

      if (iotBaglan(iotToken())) {  // se (re)connecte à iot.pinoo.io si besoin
        iotGuncelle();              // traite les commandes reçues
        projeCalistir();            // mesure et envoie
      }
    }
    ```

=== "WifiKurulum.h"

    ```cpp title="WifiKurulum.h"
    // Configuration du Wi-Fi et du jeton (SmartProv). / Wi-Fi and token setup (SmartProv).
    #pragma once
    #include <Arduino.h>

    void   wifiKurulumBaslat();    // à appeler une fois dans setup()
    void   wifiKurulumGuncelle();  // à appeler à chaque passage dans loop()
    bool   wifiBagliMi();          // connectée au Wi-Fi ?
    String iotToken();             // jeton iot.pinoo.io : page de configuration ou activation
    ```

=== "WifiKurulum.cpp"

    ```cpp title="WifiKurulum.cpp"
    // Configuration du Wi-Fi et du jeton (SmartProv). / Wi-Fi and token setup (SmartProv).
    //
    // S'il n'y a pas de Wi-Fi enregistré, la carte ouvre un réseau nommé "Pinoo_XXXX". Quand tu t'y connectes
    // avec ton téléphone, la page de configuration s'ouvre (sinon, va sur 192.168.4.1 dans le navigateur).
    // Le Wi-Fi et le jeton y sont saisis, puis gardés en mémoire dans la carte.

    #define SP_AP_PREFIX "Pinoo"  // nom du réseau de configuration : Pinoo_XXXX
    #include <SmartProv.h>
    #include "WifiKurulum.h"
    #include <Preferences.h>

    // Sur la Pinoo ESP32, la LED d'état est la USER LED (GPIO 13) et le bouton de réinitialisation est BOOT (GPIO 0).
    // La broche LED par défaut de SmartProv (GPIO 2) n'est pas utilisée, car sur cette carte elle est reliée au Moteur 1.
    static const uint8_t DURUM_LED = 13;
    static const uint8_t SIFIRLAMA_DUGMESI = 0;

    static SmartProv kurulum;

    void wifiKurulumBaslat() {
      // Ajoute une case pour le jeton iot.pinoo.io sur la page de configuration
      kurulum.addField("iot_token", "Clé d'accès de l'appareil iot.pinoo.io (jeton)", "Colle le jeton ici");
      kurulum.begin(SIFIRLAMA_DUGMESI, DURUM_LED);
      kurulum.onConnected([]() {
        Serial.print("Connectée au Wi-Fi. IP : ");
        Serial.println(kurulum.getIP());
      });
    }

    void wifiKurulumGuncelle() {
      kurulum.update();
    }

    bool wifiBagliMi() {
      return kurulum.isConnected();
    }

    // Token önce kurulum sayfasından (SmartProv) okunur. Orada yoksa Pinoo Kontrol Merkezi ile
    // aktivasyonda karta yazılan kopyaya bakılır. Böylece BOOT ile kurulum sıfırlansa da token kaybolmaz.
    // Token from the setup page first; otherwise the copy written at activation by Pinoo Control Center.
    String iotToken() {
      String t = kurulum.getField("iot_token");
      if (t.length() > 0) return t;
      Preferences p;
      if (p.begin("pinoo", true)) {
        t = p.getString("iot_token", "");
        p.end();
      }
      return t;
    }
    ```

=== "IotBaglanti.h"

    ```cpp title="IotBaglanti.h"
    // Connexion à iot.pinoo.io (ThingsBoard). / Connection to iot.pinoo.io (ThingsBoard).
    #pragma once
    #include <Arduino.h>

    bool iotBaglan(const String& token);           // se connecte si besoin ; renvoie true si connectée
    void iotGuncelle();                            // à appeler dans loop() : traite les commandes reçues
    void iotGonder(const char* ad, float deger);   // envoie une valeur à iot.pinoo.io
    ```

=== "IotBaglanti.cpp"

    ```cpp title="IotBaglanti.cpp"
    // Connexion à iot.pinoo.io (ThingsBoard). / Connection to iot.pinoo.io (ThingsBoard).

    #include <WiFi.h>
    #include <Arduino_MQTT_Client.h>
    #include <ThingsBoard.h>
    #include "IotBaglanti.h"
    #include "Proje.h"

    static const char* SUNUCU = "iot.pinoo.io";
    static const uint16_t PORT = 1883;

    static WiFiClient wifiIstemcisi;
    static Arduino_MQTT_Client mqttIstemcisi(wifiIstemcisi);
    static ThingsBoard tb(mqttIstemcisi);

    static unsigned long sonDeneme = 0;

    // Commandes venant du tableau de bord d'iot.pinoo.io. Les noms des commandes sont définis dans Proje.h.
    static RPC_Response ledKomutu(const RPC_Data& veri) {
      bool ac = veri.as<bool>();
      ledKomutuGeldi(ac);  // ce qu'il faut faire est dans Proje.cpp
      return RPC_Response("ledStatus", ac);
    }

    static const std::array<RPC_Callback, 1U> komutlar = {
      RPC_Callback{ "ledKontrol", ledKomutu }
    };

    bool iotBaglan(const String& token) {
      if (tb.connected()) {
        return true;
      }
      if (token.length() == 0) {
        return false;  // aucun jeton saisi sur la page de configuration
      }
      if (millis() - sonDeneme < 3000) {
        return false;  // attendre un peu après un essai raté
      }
      sonDeneme = millis();

      Serial.println("Connexion à iot.pinoo.io...");
      if (!tb.connect(SUNUCU, token.c_str(), PORT)) {
        Serial.println("Connexion impossible. Vérifie le jeton (tu peux refaire la configuration en maintenant BOOT 3 s).");
        return false;
      }
      tb.RPC_Subscribe(komutlar.cbegin(), komutlar.cend());
      Serial.println("Connectée à iot.pinoo.io !");
      return true;
    }

    void iotGuncelle() {
      tb.loop();
    }

    void iotGonder(const char* ad, float deger) {
      tb.sendTelemetryData(ad, deger);
    }
    ```

=== "Proje.h"

    ```cpp title="Proje.h"
    // Le projet lui-même : les modules et ce qu'ils font. / The project itself: modules and what they do.
    #pragma once
    #include <Arduino.h>

    void projeBaslat();               // dans setup() : prépare les modules
    void projeCalistir();             // dans loop() : mesure et envoie
    void ledKomutuGeldi(bool ac);     // appelée quand la commande "ledKontrol" arrive d'iot.pinoo.io
    ```

=== "Proje.cpp"

    ```cpp title="Proje.cpp"
    // Le projet lui-même : les modules et ce qu'ils font. / The project itself: modules and what they do.
    // Pour ton propre projet, il suffit de modifier ce fichier.

    #include <Pinoo.h>
    #include "Proje.h"
    #include "IotBaglanti.h"

    Pinoo_Ldr isikSensoru(DOOR5);  // Capteur de lumière sur le port 5 (avec le Wi-Fi allumé, utilise DOOR5, 8 ou 9)
    Pinoo_Led led(DOOR1);          // LED sur le port 1

    static unsigned long sonGonderim = 0;

    void projeBaslat() {
      isikSensoru.begin();
      led.begin();
    }

    void projeCalistir() {
      // envoie l'intensité lumineuse toutes les 2 secondes
      if (millis() - sonGonderim < 2000) {
        return;
      }
      sonGonderim = millis();

      int isikSiddeti = isikSensoru.getLightPercentage();  // 0-100
      iotGonder("isikSiddeti", isikSiddeti);
      Serial.print("Intensité lumineuse : %");
      Serial.println(isikSiddeti);
    }

    void ledKomutuGeldi(bool ac) {
      if (ac) led.turnOn(); else led.turnOff();
      Serial.println(ac ? "LED allumée" : "LED éteinte");
    }
    ```

***

### 4. Téléverse le code sur la carte

Branche la carte à l'ordinateur, choisis le bon port et appuie sur le bouton **Téléverser** (**Upload**). Une fois le téléversement terminé, si tu ouvres le **Moniteur série** (**Serial Monitor**) à **115200** bauds, tu peux voir ce que fait la carte.

***

### 5. Connecter la carte au Wi-Fi (c'est l'heure du provisioning !)

Maintenant, nous allons **présenter la carte à Internet pour la première fois.**

1. Au démarrage, la carte ne trouve pas de Wi-Fi enregistré et passe en **mode configuration**. La **USER LED** de la carte clignote rapidement.
2. Regarde la liste des réseaux Wi-Fi de ton téléphone. Tu verras un réseau qui commence par **« Pinoo_ »** (par exemple `Pinoo_3A7F`). Connecte-toi à ce réseau.
3. La page de configuration s'ouvre toute seule sur le téléphone. Si elle ne s'ouvre pas, va à l'adresse **192.168.4.1** dans le navigateur.
4. Choisis dans la liste le réseau Wi-Fi de ta maison ou de ton école et tape son mot de passe.
5. Dans la case **Clé d'accès de l'appareil iot.pinoo.io (jeton)**, colle la clé d'accès que tu as copiée à l'étape 1.
6. Enregistre. La carte se connecte au Wi-Fi ; la USER LED clignote d'abord lentement, puis reste allumée une fois la connexion établie.

Désormais, la carte se souvient de ces informations à chaque démarrage et se connecte toute seule. Quand tu vois le texte `Connectée à iot.pinoo.io !` dans le Moniteur série, tu commences à voir l'intensité lumineuse sur le tableau de bord d'iot.pinoo.io.

!!! tip "Changer le Wi-Fi ou le jeton"
    Pendant que la carte est connectée au Wi-Fi, maintiens le bouton **BOOT** appuyé **3 secondes**. Les informations enregistrées sont effacées et la carte repasse en mode configuration.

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

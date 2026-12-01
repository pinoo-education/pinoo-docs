---
icon: material/home-automation
---

# Rendons les objets intelligents avec Pinoo !

Avec Pinoo, rendre les objets intelligents est très simple. Cette plateforme basée sur l'ESP32 te permet de rendre programmables les appareils de tous les jours grâce à des capteurs et des modules. Mais comment ?

## C'est quoi, un relais ? À quoi ça sert ?

### Imagine le relais comme un interrupteur

Un relais est un **interrupteur qui peut s'ouvrir et se fermer électriquement**.<br>
Mais cet interrupteur, tu ne l'actionnes **pas à la main** : tu l'actionnes **avec du code ou un signal**.

> Autrement dit : « Si Pinoo envoie de l'électricité ➝ le relais s'active ➝ l'appareil branché s'allume. »

Un relais a en général 3 bornes à vis :

* **COM (Common)** : la ligne d'entrée commune
* **NO (Normally Open)** : normalement ouvert (il fonctionne quand le circuit est fermé)
* **NC (Normally Closed)** : normalement fermé (il se coupe quand le circuit est fermé)

### À quoi ça sert ?

* Allumer et éteindre une lampe
* Faire marcher une pompe à eau
* Faire sonner une sirène
* Déclencher la chaudière à distance

En bref : **il te permet de contrôler un appareil à haute tension avec une basse tension.**

***

## Contrôlons le relais avec iot.pinoo.io

Maintenant, nous allons **connecter le relais à Internet** avec la **carte Pinoo ESP32**<br>
et **l'allumer et l'éteindre à distance depuis iot.pinoo.io.**

### Matériel nécessaire

* 1 carte Pinoo ESP32
* 1 module relais
* Des câbles de connexion
* L'Arduino IDE (installé)
* Un compte iot.pinoo.io

***

## Les broches du module relais et à quoi elles servent

#### Charge (broches de branchement pour l'appareil à contrôler) :

| Nom de la broche         | Rôle                                                          |
| ------------------------ | ------------------------------------------------------------- |
| C **(Common)**           | Borne commune, c'est l'entrée du courant                      |
| **NO (Normally Open)**   | Borne qui se ferme quand le relais est actif (l'appareil se branche ici) |
| **NC (Normally Closed)** | Borne fermée quand le relais est au repos (en général inutilisée) |

***

## Comment brancher le relais ? (Étape par étape)

### Branchons un bout du câble sur le relais et l'autre bout sur le port 1.

![](../assets/sema-3.png){ width="375" loading=lazy }

Grâce à ces branchements, l'ESP32 peut envoyer au relais un signal « allume/éteins ».

***

### Branchement relais - appareil à contrôler

> Exemple : tu veux allumer et éteindre une lampe 220 V

#### Attention, sécurité ⚠️

Si tu branches un appareil 220 V, utilise toujours un **module relais isolé** et **travaille sous la surveillance d'un adulte spécialiste**.

| Borne du relais | Branchement du câble                           |
| --------------- | ---------------------------------------------- |
| C               | Câble d'alimentation qui vient de la source électrique |
| **NO**          | Câble qui va vers la lampe                     |

Quand le relais est alimenté, le circuit se ferme → **la lampe s'allume**<br>
Quand le relais est désactivé → **la lampe s'éteint**

***

### Créer un tableau de bord sur iot.pinoo.io

1. Va sur **iot.pinoo.io** et connecte-toi.
2. Dans l'onglet **Appareils** (**Devices**), crée un appareil (par exemple : Carte relais).
3. Va dans l'onglet **Tableaux de bord** (**Dashboards**) → crée un nouveau tableau de bord.
4. Ajoute un composant **Switch** dans le tableau de bord.

!!! info "Info"

    Pour créer un tableau de bord, jette un œil au guide [Créer un tableau de bord](../../iot/basics/iot-pinoo-io/dashboards.md).

![](../assets/image-91.png){ loading=lazy }

#### Réglages du Switch :

* **Initial state** : `Turn on`, `Turn off`
* **Method name** : `roleKontrol`
* **Appareil** : Carte relais (l'appareil que tu as créé)
* Appuie sur le bouton **Enregistrer** (**Save**)

***

## Le code à téléverser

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

// Relais sur le port 1. Le relais s'allume et s'éteint comme une LED, donc on le pilote avec Pinoo_Led.
Pinoo_Led role(DOOR1);

WiFiClient wifiIstemcisi;
Arduino_MQTT_Client mqttIstemcisi(wifiIstemcisi);
ThingsBoard tb(mqttIstemcisi);

// L'interrupteur (Switch) du tableau de bord appelle cette fonction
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
  role.begin();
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

  delay(20);
}
```

***

### Entre le SSID, le mot de passe et le jeton

Au début du code, remplace ces champs par tes propres informations :

```arduino
const char* WIFI_ADI   = "nom_du_wifi_de_la_maison";
const char* WIFI_SIFRE = "mot_de_passe_du_wifi";
const char* TOKEN      = "jeton d'accès copié sur iot.pinoo.io";
```

Pour obtenir le jeton, clique sur ton appareil dans iot.pinoo.io puis choisis **« Copier le jeton d'accès »** (**Copy access token**).

!!! info "Le Pinoo SDK est nécessaire"
    Le code utilise le Pinoo SDK. S'il n'est pas installé, suis les étapes de la page [Installation de l'Arduino IDE](../quick-start/install.md). Dans l'Arduino IDE, la carte choisie doit être **Pinoo ESP32**.

***

### Dernière étape : téléverse le code et teste

1. Dans l'Arduino IDE, choisis le bon port.
2. Appuie sur le bouton **Téléverser** (**Upload**).
3. Quand la carte démarre, tu verras dans le Moniteur série (**Serial Monitor**) que la connexion est établie.
4. Va sur le tableau de bord iot.pinoo.io.
5. **Allume et éteins le bouton Switch.**
6. Si tu entends le « clic » du relais et que l'appareil branché s'allume et s'éteint : TOUT EST BON !

***

### Résultat

Qu'est-ce qui a changé ?

* Le relais est **connecté à Internet**
* On peut **le contrôler à distance** depuis iot.pinoo.io
* Tu as **construit un pont** entre le monde réel et le monde numérique

Si tu veux, tu peux brancher sur le relais une **lampe**, un **système d'arrosage**, une **sirène** ou un autre appareil, et le piloter à distance.

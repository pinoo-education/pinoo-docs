---
icon: material/access-point
---

# Qu'est-ce qu'ESP Now ?

## Contrôler une LED sans fil entre des appareils ESP32 avec ESP-NOW

### Qu'est-ce qu'ESP-NOW ?

**ESP-NOW** est un protocole de communication sans fil développé par Espressif, utilisé surtout sur les appareils ESP8266 et ESP32. Il consomme peu d'énergie et communique rapidement. Contrairement aux connexions Wi-Fi classiques, il permet aux appareils de communiquer directement entre eux, sans connexion Internet.

#### Caractéristiques principales :

* **Faible consommation d'énergie :** idéal pour les systèmes qui fonctionnent sur piles.
* **Plusieurs appareils :** un appareil peut envoyer ou recevoir des données avec plusieurs appareils à la fois.
* **Faible latence :** il réagit vite dans les applications en temps réel.
* **Transmission sécurisée des données :** il permet une communication sécurisée grâce au chiffrement.
* **Pas besoin de réseau Wi-Fi :** les appareils peuvent communiquer sans SSID ni mot de passe.

***

### Projet : contrôler une LED avec un bouton

Dans ce projet, nous allons utiliser deux cartes **Pinoo ESP32**. Le but : quand on appuie sur le bouton d'une carte, la LED de l'autre carte s'allume.

#### Matériel nécessaire :

* 2x ESP32 Pinoo
* 1x bouton
* 1x LED
* Câbles de connexion

***

### Branchements

#### Carte émettrice (bouton) :

* **GPIO16 (port 1)**
*

![](../assets/sema-2.png){ width="375" loading=lazy }

***

#### Carte réceptrice (LED) :

* **GPIO16 (port 1)**
*

![](../assets/sema-1.png){ width="375" loading=lazy }

***

### Étape 1 : le code de la carte réceptrice

Commence par téléverser le code ci-dessous sur la carte réceptrice, puis copie l'adresse MAC de la carte (par exemple `C8:F0:9E:9E:0B:D0`) depuis le **Moniteur série** (**Serial Monitor**).

```cpp
#include <esp_now.h>
#include <WiFi.h>

#define LED_PIN 16

typedef struct {
  bool buttonPressed;
} struct_message;

struct_message incomingData;

void onDataRecv(const esp_now_recv_info_t *recv_info, const uint8_t *data, int len) {
  if (len == sizeof(incomingData)) {
    memcpy(&incomingData, data, len);
    Serial.print("État du bouton : ");
    Serial.println(incomingData.buttonPressed ? "APPUYÉ" : "RELÂCHÉ");

    digitalWrite(LED_PIN, incomingData.buttonPressed ? HIGH : LOW);
  }
}

void setup() {
  Serial.begin(115200);
  pinMode(LED_PIN, OUTPUT);
  digitalWrite(LED_PIN, LOW);

  WiFi.mode(WIFI_STA);
  WiFi.disconnect();

  if (esp_now_init() != ESP_OK) {
    Serial.println("Impossible de démarrer ESP-NOW");
    return;
  }

  Serial.print("Ton adresse MAC : ");
  Serial.println(WiFi.macAddress()); // L'adresse à ajouter dans le code de l'émetteur

  esp_now_register_recv_cb(onDataRecv);
}

void loop() {
  // La carte écoute en permanence
}
```

***

### Étape 2 : le code de la carte émettrice

Dans le code ci-dessous, écris sur la ligne suivante **l'adresse MAC de la carte réceptrice** que tu viens de copier, en l'adaptant à ta propre carte :

```cpp
uint8_t receiverMac[] = {0xC8, 0xF0, 0x9E, 0x9E, 0x0B, 0xD0}; // L'adresse MAC de ta carte réceptrice
```

#### Le code de la carte émettrice :

```cpp
#include <esp_now.h>
#include <WiFi.h>

#define BUTTON_PIN 16

// Écris ici l'adresse MAC de l'ESP32 récepteur
uint8_t receiverMac[] = {0xC8, 0xF0, 0x9E, 0x9E, 0x0B, 0xD0};

bool lastButtonState = HIGH;

typedef struct {
  bool buttonPressed;
} struct_message;

struct_message myData;

void setup() {
  Serial.begin(115200);
  pinMode(BUTTON_PIN, INPUT_PULLUP);  // Résistance de tirage (pull-up) interne activée

  WiFi.mode(WIFI_STA);
  WiFi.disconnect();

  if (esp_now_init() != ESP_OK) {
    Serial.println("Impossible de démarrer ESP-NOW");
    return;
  }

  esp_now_peer_info_t peerInfo = {};
  memcpy(peerInfo.peer_addr, receiverMac, 6);
  peerInfo.channel = 0;
  peerInfo.encrypt = false;

  if (esp_now_add_peer(&peerInfo) != ESP_OK) {
    Serial.println("Impossible d'ajouter le pair");
    return;
  }

  Serial.println("Émetteur prêt !");
}

void loop() {
  bool buttonState = digitalRead(BUTTON_PIN);

  if (buttonState != lastButtonState) {
    lastButtonState = buttonState;

    myData.buttonPressed = (buttonState == LOW); // true si le bouton est appuyé

    esp_err_t result = esp_now_send(receiverMac, (uint8_t *)&myData, sizeof(myData));
    Serial.println(result == ESP_OK ? "Message envoyé" : "Erreur d'envoi !");

    delay(200); // Temps de rebond du bouton
  }
}
```

***

### Résultat

Une fois les codes ci-dessus téléversés sur les deux cartes et les branchements faits :

* **quand on appuie sur le bouton de la carte émettrice**,
* **la LED de la carte réceptrice s'allume**,
* **et quand on relâche le bouton, la LED s'éteint**.

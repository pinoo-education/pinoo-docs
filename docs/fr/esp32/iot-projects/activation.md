---
icon: material/shield-check-outline
---

# Activation de Pinoo ESP32

### Qu'est-ce que l'activation ?

L'activation **relie ta Pinoo ESP32 à ton compte iot.pinoo.io**. L'application **Pinoo Control Center** le fait pour toi :

* Elle lit le numéro de série de la carte,
* Elle relie la carte à ton adresse e-mail et crée ton appareil sur iot.pinoo.io,
* Elle écrit la **clé (token)** de l'appareil dans la mémoire de la carte.

Après l'activation, les exemples IoT lisent le token dans la mémoire de la carte tout seuls. Tu n'as pas besoin de le copier-coller.

!!! info "L'activation se fait en Bluetooth"
    L'application se connecte à la carte par le **Bluetooth intégré** de l'ESP32. Le Wi-Fi n'est pas utilisé pour l'activation ; il sert seulement à envoyer les données à iot.pinoo.io.

### De quoi as-tu besoin ?

* La Pinoo ESP32 et un câble USB
* L'Arduino IDE avec le paquet de cartes Pinoo
* Un téléphone ou un ordinateur avec Bluetooth
* **Pinoo Control Center** : l'application pour téléphone, ou la [version web](https://pinoo-education.github.io/pinoo-control-center/) dans **Chrome** ou **Edge** sur un ordinateur (Firefox et Safari ne prennent pas en charge le Bluetooth dans le navigateur)
* Une adresse e-mail dont tu peux lire les messages

<div class="pinoo-steps" markdown>

### Téléverse le logiciel d'activation

Dans l'Arduino IDE, ouvre **Fichier > Exemples > Pinoo Modules > Pinoo\_ESP32 > PCC\_Activation** et téléverse-le dans la carte. Le code complet est à la fin de cette page.

À la fin du téléversement, ouvre le **Moniteur série** à 115200 bauds pour voir le numéro de série et le nom Bluetooth de la carte.

### Ouvre Pinoo Control Center

Sur la page d'accueil de l'application, touche **Activation de la carte**. À la question « Quelle carte actives-tu ? », choisis **Pinoo ESP32** et appuie sur **Continuer**.

### Connecte-toi à la carte

Appuie sur **Choisir la carte**. La carte apparaît dans la liste sous le nom **Pinoo-XXXX** (XXXX correspond aux 4 derniers caractères du numéro de série) ; choisis-la.

Une fois connectée, l'application affiche le **numéro de série** de la carte. Appuie sur **Continuer**.

### Saisis ton adresse e-mail

Tape ton adresse e-mail et appuie sur **Envoyer le code**. Un code de vérification à 6 chiffres est envoyé à cette adresse. S'il n'arrive pas, regarde dans le dossier des courriers indésirables (spam).

### Saisis le code

Tape le code à 6 chiffres et appuie sur **Activer**. Si le code expire, tu peux en demander un nouveau avec **Envoyer un nouveau code**.

### Le token est écrit dans la carte

L'application enregistre le token dans la carte. **N'éteins pas la carte** pendant ce temps. Quand tu vois le message de fin (« La carte est reliée à ... »), l'activation est terminée.

</div>

### Après l'activation

1. Téléverse l'exemple **IoT\_Provisioning** de la page [Connexion Wi-Fi (provisioning)](wifi-provisioning.md), ou l'exemple ThingsBoard. Le token reste dans la mémoire de la carte même quand tu téléverses un nouveau logiciel.
2. Sur la page de configuration Wi-Fi, choisis le Wi-Fi de ta maison et tape son mot de passe. **Laisse la case du token vide.**
3. Connecte-toi à [iot.pinoo.io](https://iot.pinoo.io) avec l'e-mail utilisé pour l'activation. Tes informations de connexion sont envoyées par e-mail. Sur la page **Actifs > Appareils** (*Varlıklar > Cihazlar* dans l'interface en turc), la colonne **État** de ta carte doit afficher **Actif**.

### Dépannage

| Problème | Que faire ? |
|---|---|
| **Pinoo-XXXX** n'apparaît pas dans la liste | Vérifie que PCC\_Activation est installé. Vérifie que la carte est alimentée par USB. Dans un navigateur, utilise Chrome ou Edge. |
| « La carte n'a pas envoyé son numéro de série » | PCC\_Activation n'est peut-être pas installé. Refais l'étape 1. |
| « Cette carte appartient à un autre compte » | La carte a déjà été activée avec un autre e-mail. Si tu choisis **Oui, la déplacer**, le lien avec l'ancien compte et l'ancien token ne fonctionnent plus. |
| « Cet e-mail est déjà relié à une autre carte » | Chaque e-mail est relié à une seule carte. Essaie une autre adresse e-mail. |
| L'appareil apparaît **Inactif** sur le tableau de bord | Vérifie que tu as téléversé l'exemple IoT et configuré le Wi-Fi. Lis les messages dans le Moniteur série. |

### Code d'activation

??? example "PCC_Activation.ino (code complet)"

    ```arduino title="PCC_Activation.ino"
    /**
     * @file PCC_Activation.ino
     * @brief Pinoo ESP32 — activation de la carte avec l'application Pinoo Control Center (PCC).
     *
     * Activation par Bluetooth : l'application lit le numéro de série de la carte, la relie
     * à ton compte et écrit le token iot.pinoo.io dans la carte. Téléverse ensuite
     * IoT_Provisioning ou ThingsBoard. Le Wi-Fi sert seulement à envoyer les données IoT.
     *
     * La carte apparaît sous le nom "Pinoo-XXXX". Service BLE : Nordic UART (6E400001-...).
     * Les commandes se terminent par '#' :
     *   Z#         -> Z<série>#     série = MAC eFuse, 12 caractères hex majuscules
     *   K<token>#  -> KOK# / KERR#  écrit le token en mémoire flash (NVS)
     *   K?#        -> K1# / K0#     y a-t-il un token dans la carte
     *
     * Le token est écrit à deux endroits :
     *   a) Preferences "pinoo" / "iot_token" (lu par l'exemple ThingsBoard)
     *   b) le champ "iot_token" de SmartProv (lu par l'exemple IoT_Provisioning)
     */

    #include <Arduino.h>
    #include <BLE.h>
    #include <Preferences.h>

    BLEStream ble;
    String gelen;
    String seri;

    String seriNumarasi() {
      uint64_t mac = ESP.getEfuseMac();  // ordre des octets : le premier octet est dans les 8 bits de poids faible
      char buf[13];
      for (int i = 0; i < 6; i++) {
        sprintf(buf + i * 2, "%02X", (uint8_t)(mac >> (8 * i)));
      }
      buf[12] = '\0';
      return String(buf);
    }

    // ------------------------------------------------------------------ token

    bool smartProvAlaninaYaz(const String& token) {
      // Les champs SmartProv sont dans l'espace "smartprov" sous la forme fk<i>/fv<i>/ff<i> (4 au plus).
      Preferences p;
      if (!p.begin("smartprov", false)) return false;
      int yuva = -1;
      for (int i = 0; i < 4 && yuva < 0; i++) {
        String k = "fk" + String(i);
        if (p.getBool(("ff" + String(i)).c_str(), false) && p.getString(k.c_str(), "") == "iot_token") yuva = i;
      }
      for (int i = 0; i < 4 && yuva < 0; i++) {
        if (!p.getBool(("ff" + String(i)).c_str(), false)) yuva = i;
      }
      bool ok = false;
      if (yuva >= 0) {
        ok = p.putString(("fk" + String(yuva)).c_str(), "iot_token") > 0 &&
             p.putString(("fv" + String(yuva)).c_str(), token) > 0 &&
             p.putBool(("ff" + String(yuva)).c_str(), true) > 0;
      }
      p.end();
      return ok;
    }

    bool tokenYaz(const String& token) {
      if (token.length() == 0 || token.length() > 63) return false;
      Preferences p;
      if (!p.begin("pinoo", false)) return false;
      bool ok = p.putString("iot_token", token) == token.length();
      p.end();
      if (!ok) return false;
      smartProvAlaninaYaz(token);  // si cela échoue, l'enregistrement principal suffit
      Serial.println("Token karta yazildi.");
      return true;
    }

    bool tokenVar() {
      Preferences p;
      if (!p.begin("pinoo", true)) return false;
      bool var = p.getString("iot_token", "").length() > 0;
      p.end();
      return var;
    }

    // ------------------------------------------------------------------ Bluetooth

    void yanitla(const String& s) {
      ble.print(s);
      ble.print('#');
    }

    void komutIsle(const String& k) {
      if (k.length() == 0) return;
      if (k == "Z") {
        yanitla("Z" + seri);
      } else if (k == "K?") {
        yanitla(tokenVar() ? "K1" : "K0");
      } else if (k[0] == 'K') {
        yanitla(tokenYaz(k.substring(1)) ? "KOK" : "KERR");
      }
    }

    // ------------------------------------------------------------------

    void setup() {
      Serial.begin(115200);
      seri = seriNumarasi();
      String ad = "Pinoo-" + seri.substring(8);
      BTStatus st = ble.begin(ad);
      Serial.printf("Pinoo ESP32 aktivasyon. Seri: %s, BLE adi: %s (%s), token: %s\n",
                    seri.c_str(), ad.c_str(), st ? "OK" : st.toString(), tokenVar() ? "var" : "yok");
    }

    void loop() {
      while (ble.available()) {
        char c = (char)ble.read();
        if (c == '#') {
          komutIsle(gelen);
          gelen = "";
        } else if (c == '\n' || c == '\r') {
          gelen = "";
        } else if (gelen.length() < 80) {
          gelen += c;
        }
      }
      delay(2);
    }
    ```

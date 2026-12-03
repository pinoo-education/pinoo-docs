---
icon: material/cloud-sync
---

# iot.pinoo.io ile Pinoo Moto Nasıl Kullanılır?

Pinoo Moto; güçlü motor sürücüleri, zengin RJ11 portları ve dahili bileşenleriyle robotik projelerinin merkezindedir. Bu kartı **iot.pinoo.io** (ThingsBoard tabanlı IoT platformu) ile buluşturduğumuzda, robotumuzu ve sensörlerimizi dünyanın her yerinden internet üzerinden izleyebilir ve kontrol edebilir hale geliriz.

Pinoo Moto'ya kablosuz internet yeteneği kazandırmak için kart üzerindeki özel sokete harici **ESP-01 (ESP8266 Wi-Fi)** modülü takılır.

Bu yeni mimaride:

* **ESP-01 (Şeffaf Köprü):** Kodun içerisine hiçbir Wi-Fi adı, şifresi veya sunucu token'ı yazılmaz. **SmartProv** kütüphanesi sayesinde modül ilk açılışta bir Wi-Fi erişim noktası (Captive Portal) açar. Telefonundan bağlanıp ev/okul Wi-Fi bilgilerini ve `iot.pinoo.io` token'ını web arayüzünden kaydedersin. ESP-01 sadece **"Al - Ver - Gönder"** görevi görür; Pinoo Moto'dan gelen veriyi doğrudan buluta basar, buluttan gelen uzaktan kontrol (RPC) emirlerini doğrudan Pinoo Moto'ya aktarır.
* **Pinoo Moto (Beyin & Mantık):** Tüm sensör okuma, motor sürme, eyleyici çalıştırma ve RPC fonksiyon tanımlamaları Pinoo Moto tarafında yapılır.

***

## 1. Çalışma Mantığı ve Mimari

Pinoo Moto'nun kalbinde yer alan **ATmega328P** mikrodenetleyicisi ile **ESP-01** Wi-Fi çipi birlikte tam bir uyum içinde çalışır:

```mermaid
flowchart LR
    Sensors["Pinoo Sensörler / Motorlar"] <--> PinooMoto["Pinoo Moto (ATmega328P)\nSensör Okur / Motor Sürer / RPC İşler"]
    PinooMoto <-->|"Seri Port (UART)\n9600 Baud (D0/D1)"| ESP01["ESP-01 (SmartProv)\nŞeffaf Wi-Fi & MQTT Köprüsü"]
    ESP01 <-->|"Wi-Fi (MQTT 1883)"| Cloud["iot.pinoo.io\n(ThingsBoard Bulutu)"]
```

* **Telemetri (Yukarı Akış):** Pinoo Moto seri porttan `{"light":80}` veya `{"temp":24}` formatında bir satır yazar. ESP-01 bunu yakalar ve `v1/devices/me/telemetry` MQTT konusuna basar.
* **RPC Kontrol (Aşağı Akış):** ThingsBoard panelinden bir butona basıldığında sunucu `{"method":"setMotor","params":180}` gönderir. ESP-01 bu paketi yakalayıp Pinoo Moto'ya `RPC:1:{"method":"setMotor","params":180}` satırı olarak seri porttan yollar. Pinoo Moto bunu çalıştırıp motoru sürer.

***

## 2. Donanım ve Pin Yapısı

ESP-01 modülü 8 adet bacağa sahiptir. Pinoo Moto kartı üzerinde bu modül için özel tasarlanmış 2x4 dişi header soket yer alır.

| ESP-01 Pini     | İşlevi                                   | Pinoo Moto Karşılığı                  |
| --------------- | ---------------------------------------- | ------------------------------------- |
| **VCC**         | 3.3V Güç Girişi                          | Kart üzerindeki 3.3V regülatör çıkışı |
| **GND**         | Toprak (0V)                              | Sistem Toprağı (GND)                  |
| **TX**          | Seri Veri Gönderim (Transmit)            | Pinoo Moto D0 (RX)                    |
| **RX**          | Seri Veri Alma (Receive)                 | Pinoo Moto D1 (TX)                    |
| **CH\_PD (EN)** | Çip Aktifleştirme                        | 3.3V (Dahili High çekili)             |
| **RST**         | Reset Pini                               | Normalde boştur                       |
| **GPIO0**       | Çalışma / Flash Modu (Fabrika Sıfırlama) | Normal çalışmada High / Boşta         |
| **GPIO2**       | Durum LED'i                              | Durum göstergesi                      |

!!! warning "Dikkat"

    **3.3V GERİLİM UYARISI:** ESP-01 modülü kesinlikle 3.3V ile çalışır. 5V ile beslenirse kalıcı hasar görebilir. Pinoo Moto kartındaki dahili soket, bu gerilim dönüşümünü otomatik sağlar.

***

## 3. ESP-01 Modülü Nasıl Programlanır?

ESP-01 modülü üzerinde doğrudan bir USB girişi bulunmaz. Bu nedenle firmware yazılımını karta yüklemek için bir USB programlayıcı kullanılır:

### Yöntem 1: ESP-01 USB Programlama Adaptörü ile (Önerilen)

Piyasada yaygın bulunan CH340 çipli ESP-01 USB adaptörleri en pratik çözümdür:

1. **Programlama Modu Anahtarı Varsa:** Üzerindeki minik sürgülü anahtarı `PROG` moduna getir, ESP-01'i tak ve bilgisayarın USB portuna bağla.
2. **Anahtar Yoksa:** ESP-01'in `GPIO0` bacağı ile `GND` bacağı arasına geçici olarak bir jumper veya butonla köprü at. USB'ye taktığın anda modül programlama modunda açılacaktır.

### Yöntem 2: USB-TTL (FTDI / CP2102) Çevirici ile

* **USB-TTL 3.3V** -> ESP-01 VCC ve CH\_PD (EN)
* **USB-TTL GND** -> ESP-01 GND ve GPIO0 (Yükleme anında GND'ye bağlı olmalı)
* **USB-TTL RX** -> ESP-01 TX
* **USB-TTL TX** -> ESP-01 RX

***

## 4. Arduino IDE Kurulumu

ESP-01 için **PubSubClient** ve **SmartProv** kütüphanelerini ayrıca kurman (ya da ZIP olarak eklemen) gerekmez, ikisi de **Pinoo ESP8266 Boards** paketiyle birlikte gelir. Bunun için iki paket kurulur: ESP8266 çekirdeği ve Pinoo ESP8266 Boards. Pinoo paketi çekirdeği ESP8266 paketinden kullanır.

<div class="pinoo-steps" markdown>

### Kart yöneticisi adreslerini ekle

**Dosya > Tercihler** menüsünde **Ek Devre Kartları Yöneticisi URL'leri** alanına şu iki adresi (her biri ayrı satırda) ekle. Pinoo AVR / ESP32 için daha önce eklediysen sadece olmayanı ekle:

```
https://arduino.esp8266.com/stable/package_esp8266com_index.json
https://raw.githubusercontent.com/mobilitysoftware/pinoo_boards_arduino/main/package_pinoo_index.json
```

### ESP8266 çekirdeğini kur

**Araçlar > Kart > Kart Yöneticisi...** menüsünde `esp8266` ara ve **esp8266 by ESP8266 Community** paketini kur. Pinoo ESP-01 kartı **3.1.2** sürümüyle test edilmiştir.

### Pinoo ESP8266 Boards paketini kur

Aynı Kart Yöneticisi'nde `Pinoo ESP8266 Boards` ara ve **Kur**'a bas. SmartProv ve PubSubClient kütüphaneleri bu pakette hazır gelir.

### Kartı seç

**Araçlar > Kart > Pinoo ESP8266 Boards > Pinoo ESP-01 (ESP8266)** seç. Flash boyutu (1MB, FS 64KB) ve yükleme hızı (115200) bu kart tanımında hazır ayarlıdır. Sadece **Port** olarak ESP-01 adaptörünün COM portunu seç.

</div>

!!! info "Bilgi"

    Daha önce "Generic ESP8266 Module" ve elle kurulmuş SmartProv ile çalışıyorsan, SmartProv ve PubSubClient'ı kendi kütüphane klasöründen kaldırıp Pinoo paketine geçmen önerilir. İki farklı sürüm derleme çakışmasına yol açabilir.

***

## 5. ESP-01 SmartProv Firmware Kodu (Şeffaf Köprü)

Kod, SDK içindeki `examples/Pinoo_Moto/ThingsBoard_ESP01/ESP01_ThingsBoard_Firmware` örneğiyle birebir aynıdır. Arduino IDE'de **Dosya > Örnekler > Pinoo > Pinoo\_Moto > ThingsBoard\_ESP01** altından da açabilirsin.

Aşağıdaki yazılımı ESP-01 modülüne yükle. Kod içerisine **hiçbir Wi-Fi şifresi veya token yazmana gerek yoktur!**

```cpp
/**
 * @file ESP01_ThingsBoard_Firmware.ino
 * @brief Pinoo Moto için Akıllı Yapılandırmalı (SmartProv) Şeffaf IoT Köprüsü
 * 
 * Bu yazılım ESP-01 (ESP8266) modülüne yüklenir.
 * 
 * ÖZELLİKLER:
 * 1. SmartProv Captive Portal:
 *    - İlk açılışta veya ağa bağlanamadığında "Pinoo_Moto_IoT_XXXX" adında bir Wi-Fi erişim noktası (AP) açar.
 *    - Kullanıcı telefon/bilgisayarla bağlanarak Wi-Fi ağını, şifresini ve ThingsBoard Token / Sunucu bilgilerini girer.
 *    - Kod içine hiçbir Wi-Fi veya API bilgisi sabit (hardcoded) yazılmaz!
 * 
 * 2. Şeffaf "Al - Ver - Gönder" İletişim Hattı:
 *    - ESP-01 üzerinde hiçbir sensör ya da motor mantığı barındırmaz.
 *    - Pinoo Moto'dan seri port üzerinden gelen telemetri satırlarını (JSON formatında) doğrudan ThingsBoard'a basar.
 *    - ThingsBoard'dan gelen uzaktan kontrol (RPC) emirlerini doğrudan seri porttan Pinoo Moto'ya iletir.
 *    - Pinoo Moto'dan "SYS:RESET_WIFI" komutu geldiğinde kayıtlı ağ bilgilerini silip tekrar kurulum moduna geçer.
 *    - Kart Pinoo Kontrol Merkezi ile aktive edildiyse Pinoo Moto token'ı "SYS:TOKEN:<token>" ile verir.
 *      Bu durumda kurulum sayfasında token kutusu boş bırakılabilir. Aktivasyon token'ı varsa
 *      kurulum sayfasındaki token'dan önce gelir (eski bir token sayfada kalmış olabilir).

 * 
 * Donanım:
 *   - ESP-01 (ESP8266, 1MB Flash)
 *   - Seri Port: 9600 Baud (Pinoo Moto ile uyumlu)
 * 
 * Kütüphaneler (hepsi "Pinoo ESP8266 Boards" paketiyle birlikte gelir, ayrıca kurulmaz):
 *   - SmartProv (v2.1.3+)
 *   - PubSubClient (TBPubSubClient)
 * Arduino IDE kartı: Araçlar > Kart > Pinoo ESP8266 Boards > Pinoo ESP-01 (ESP8266)
 * 
 * @author Pinoo Robotics
 */

#define SP_AP_PREFIX        "Pinoo_Moto_IoT" // Kurulum AP adı: Pinoo_Moto_IoT_XXXX
#define SP_RESET_PIN        0                // GPIO0 (Fabrika sıfırlama butonu)
#define SP_LED_PIN          2                // GPIO2 (Durum LED'i)
#define SP_RESET_HOLD_MS    3000             // Sıfırlama için basılı tutma süresi

#define MQTT_MAX_PACKET_SIZE 512             // ThingsBoard için yeterli MQTT paket boyutu

#include <ESP8266WiFi.h>
#include <PubSubClient.h>
#include <SmartProv.h>

// =============================================================================
// NESNELER VE TANIMLAMALAR
// =============================================================================
SmartProv prov;
WiFiClient espClient;
PubSubClient mqttClient(espClient);

#define SERIAL_BAUD 9600

// ThingsBoard Yapılandırma Parametreleri
String tbServer = "iot.pinoo.io";
int    tbPort   = 1883;
String tbToken  = "";
bool   tokenFromBoard  = false;  // Pinoo Moto aktivasyon token'ı verdi mi? (verdiyse o kullanılır)

unsigned long lastMqttRetry = 0;
bool tbConnectedLast = false;

// =============================================================================
// THINGSBOARD RPC (UZAKTAN KONTROL) GERİ ÇAĞIRMA (CALLBACK)
// =============================================================================
// ThingsBoard'dan gelen RPC komutlarını olduğu gibi Pinoo Moto'ya iletir (Şeffaf Köprü).
void onMqttMessage(char* topic, byte* payload, unsigned int length) {
  String message = "";
  for (unsigned int i = 0; i < length; i++) {
    message += (char)payload[i];
  }

  // Topic formatı: v1/devices/me/rpc/request/{requestId}
  String topicStr = String(topic);
  String requestId = "";
  int lastSlash = topicStr.lastIndexOf('/');
  if (lastSlash != -1) {
    requestId = topicStr.substring(lastSlash + 1);
  }

  // Pinoo Moto'ya iletilen format:
  // RPC:<requestId>:<payload_json>
  // Örn: RPC:1:{"method":"setMotor","params":180}
  Serial.print("RPC:");
  Serial.print(requestId);
  Serial.print(":");
  Serial.println(message);
}

// =============================================================================
// THINGSBOARD MQTT BAĞLANTISI
// =============================================================================
boolean connectThingsBoard() {
  if (tbToken.length() == 0) {
    Serial.println("[ERROR:TB_TOKEN_EMPTY]");
    return false;
  }

  Serial.println("[STATUS:TB_CONNECTING]");
  // ThingsBoard MQTT'de kullanıcı adı Device Token'dır, şifre boştur.
  if (mqttClient.connect("PinooMoto_Bridge", tbToken.c_str(), NULL)) {
    Serial.println("[STATUS:TB_CONNECTED]");
    // RPC komutlarını dinle
    mqttClient.subscribe("v1/devices/me/rpc/request/+");
    tbConnectedLast = true;
    return true;
  } else {
    Serial.print("[ERROR:TB_CONNECT_FAILED:");
    Serial.print(mqttClient.state());
    Serial.println("]");
    tbConnectedLast = false;
    return false;
  }
}

// =============================================================================
// SETUP
// =============================================================================
void setup() {
  Serial.begin(SERIAL_BAUD);
  delay(100);

  Serial.println("\n[PINOO_MOTO_ESP01_SMARTPROV_START]");

  // SmartProv Kurulum Sayfasına Özel Form Alanları Ekleme
  // Bu alanlar captive portal sayfasında kullanıcının karşısına çıkar:
  prov.addField("tb_token",  "ThingsBoard Cihaz Token (Access Token)", "Token yapistiriniz");
  prov.addField("tb_server", "ThingsBoard Sunucu Adresi",              "iot.pinoo.io");
  prov.addField("tb_port",   "ThingsBoard Port (Standart: 1883)",      "1883");

  // SmartProv Başlat
  prov.begin(SP_RESET_PIN, SP_LED_PIN);

  // Wi-Fi bağlandığında çalışacak callback
  prov.onConnected([]() {
    Serial.println("[STATUS:WIFI_CONNECTED]");
    Serial.print("[INFO:IP:");
    Serial.print(prov.getIP());
    Serial.println("]");

    // Kayıtlı ThingsBoard parametrelerini flash'tan oku
    String savedServer = prov.getField("tb_server");
    String savedPort   = prov.getField("tb_port");
    String savedToken  = prov.getField("tb_token");

    if (savedServer.length() > 0) tbServer = savedServer;
    if (savedPort.length() > 0)   tbPort   = savedPort.toInt();
    if (savedToken.length() > 0 && !tokenFromBoard) tbToken = savedToken;

    Serial.print("[INFO:TB_SERVER:");
    Serial.print(tbServer);
    Serial.println("]");

    mqttClient.setServer(tbServer.c_str(), tbPort);
    mqttClient.setCallback(onMqttMessage);

    connectThingsBoard();
  });
}

// =============================================================================
// LOOP
// =============================================================================
void loop() {
  // 1. SmartProv Durum Makinesini Güncelle (Captive Portal / Wi-Fi bağlantısı)
  prov.update();

  // Kurulum modunda ise (AP açık)
  if (prov.isSetupMode()) {
    // Kurulum modunda olduğunu Pinoo Moto'ya periyodik bildirebiliriz
    static unsigned long lastSetupNotify = 0;
    if (millis() - lastSetupNotify > 5000) {
      lastSetupNotify = millis();
      Serial.println("[STATUS:SETUP_MODE]");
    }
  }

  // 2. Wi-Fi ve MQTT Yönetimi
  if (prov.isConnected()) {
    if (!mqttClient.connected()) {
      if (tbConnectedLast) {
        Serial.println("[STATUS:TB_DISCONNECTED]");
        tbConnectedLast = false;
      }

      unsigned long now = millis();
      if (now - lastMqttRetry > 5000) {
        lastMqttRetry = now;
        connectThingsBoard();
      }
    } else {
      mqttClient.loop();
    }
  }

  // 3. ŞEFFAF KÖPRÜ: Pinoo Moto'dan Seri Porttan Gelen Verileri Oku
  if (Serial.available()) {
    String line = Serial.readStringUntil('\n');
    line.trim();

    if (line.length() > 0) {
      // TELEMETRİ GÖNDERİMİ:
      // Pinoo Moto doğrudan JSON satırı gönderdiyse {"temp":25,...} veya TELEMETRY:{...}
      if (line.startsWith("{") && line.endsWith("}")) {
        if (mqttClient.connected()) {
          mqttClient.publish("v1/devices/me/telemetry", line.c_str());
          Serial.println("[STATUS:TELEMETRY_SENT]");
        } else {
          Serial.println("[ERROR:TB_NOT_CONNECTED]");
        }
      }
      else if (line.startsWith("TELEMETRY:") || line.startsWith("telemetry:")) {
        String payload = line.substring(line.indexOf(':') + 1);
        payload.trim();
        if (mqttClient.connected()) {
          mqttClient.publish("v1/devices/me/telemetry", payload.c_str());
          Serial.println("[STATUS:TELEMETRY_SENT]");
        } else {
          Serial.println("[ERROR:TB_NOT_CONNECTED]");
        }
      }
      // ATTRIBUTE (ÖZNİTELİK) GÖNDERİMİ:
      // Pinoo Moto kart özellikleri göndermek isterse (örn: ATTR:{"firmware":"1.0"})
      else if (line.startsWith("ATTR:") || line.startsWith("attr:")) {
        String payload = line.substring(line.indexOf(':') + 1);
        payload.trim();
        if (mqttClient.connected()) {
          mqttClient.publish("v1/devices/me/attributes", payload.c_str());
          Serial.println("[STATUS:ATTR_SENT]");
        }
      }
      // RPC YANITI:
      // ThingsBoard'a RPC sonucu dönmek gerekirse (örn: RPC_RESP:1:{"status":"ok"})
      else if (line.startsWith("RPC_RESP:")) {
        int firstColon = line.indexOf(':');
        int secondColon = line.indexOf(':', firstColon + 1);
        if (secondColon != -1) {
          String reqId = line.substring(firstColon + 1, secondColon);
          String respPayload = line.substring(secondColon + 1);
          String topic = "v1/devices/me/rpc/response/" + reqId;
          if (mqttClient.connected()) {
            mqttClient.publish(topic.c_str(), respPayload.c_str());
          }
        }
      }
      // AKTİVASYON TOKEN'I:
      // Pinoo Moto, Pinoo Kontrol Merkezi aktivasyonunda kaydedilen token'ı gönderir
      // (SYS:TOKEN:<token>). Kurulum sayfasındaki token'dan önce gelir.
      // Token is kept in RAM only; Pinoo Moto sends it again after every restart.
      else if (line.startsWith("SYS:TOKEN:")) {
        String t = line.substring(10);
        t.trim();
        if (t.length() > 0 && t.length() < 64 && t != tbToken) {
          tbToken = t;
          tokenFromBoard = true;
          Serial.println("[STATUS:TOKEN_FROM_BOARD]");
          if (mqttClient.connected()) mqttClient.disconnect();
          lastMqttRetry = 0;  // hemen yeniden bağlan / reconnect right away
        }
      }
      // SİSTEM / AYAR SIFIRLAMA EMRİ:
      // Pinoo Moto üzerindeki bir buton ile Wi-Fi/Token sıfırlanmak istenirse
      else if (line == "SYS:RESET_WIFI" || line == "RESET_WIFI") {
        Serial.println("[ACTION:RESETTING_CREDENTIALS]");
        prov.resetCredentials();
      }
      // DURUM SORGUSU
      else if (line == "SYS:STATUS?" || line == "STATUS?") {
        Serial.print("[STATUS:WIFI=");
        Serial.print(prov.isConnected() ? "CONNECTED" : (prov.isSetupMode() ? "SETUP_MODE" : "DISCONNECTED"));
        Serial.print(",TB=");
        Serial.print(mqttClient.connected() ? "CONNECTED" : "DISCONNECTED");
        Serial.println("]");
      }
    }
  }
}
```

***

## 6. SmartProv ile İlk Kurulum (Provisioning) Nasıl Yapılır?

Firmware yüklendikten sonra cihaz ilk kez çalıştırıldığında kayıtlı bir ağ bulamayacağı için kurulum moduna geçer:

1. Telefon veya bilgisayarının Wi-Fi ayarlarını aç.
2. Listede görünen **`Pinoo_Moto_IoT_XXXX`** ağına bağlan.
3. Bağlandığın anda tarayıcında otomatik olarak **SmartProv Kurulum Sayfası** açılacaktır (Açılmazsa tarayıcıdan `192.168.4.1` adresine git).
4. **Wi-Fi Seçimi:** Çevredeki ağlar taranır; ev veya okul ağını seçip şifresini gir.
5. **ThingsBoard Bilgileri:**
   * **ThingsBoard Cihaz Token:** Kartını [Pinoo Kontrol Merkezi ile aktive ettiysen](activation.md) **boş bırak**: token Pinoo Moto'da kayıtlıdır ve ESP-01'e kendiliğinden verilir. Aktive etmediysen [iot.pinoo.io](https://iot.pinoo.io) üzerinden aldığın cihaz erişim belirtecini (Access Token) yapıştır.
   * **ThingsBoard Sunucu Adresi:** Varsayılan olarak `iot.pinoo.io` kalabilir.
   * **ThingsBoard Port:** Standart olarak `1883` kalabilir.
6. **Kaydet (Save)** butonuna bas.
7. Modül bilgileri kalıcı hafızaya yazar, yeniden başlar ve doğrudan Wi-Fi ağına ve ThingsBoard sunucusuna bağlanır!

!!! warning "Dikkat"

    Kurulum modunda Pinoo Moto'daki RGB LED **turuncu** yanar. Cihazı yeni bir ağa taşırken ya da token değiştirirken bu moda yeniden girmen gerekir.

!!! success "Başarılı"

    **Ayarları yeniden değiştirmek istersen:**

    * ESP-01 üzerindeki GPIO0 pinini GND'ye 3 saniye basılı tutabilir,
    * Seri porttan `SYS:RESET_WIFI` komutunu gönderebilir,
    * ya da ThingsBoard panelinden `resetWifi` komutunu çalıştırabilirsin.

    Modül hafızayı temizleyip tekrar AP kurulum modunu açar.

***

## 7. ÇOK ÖNEMLİ: Pinoo Moto'ya Kod Yükleme Kuralı

!!! danger "Önemli"

    **SERİ PORT ÇAKIŞMASI KURALI:** Pinoo Moto kartının mikrodenetleyicisi (ATmega328P), üzerindeki Type-C USB portu ve ESP-01 soketiyle **aynı D0 (RX) ve D1 (TX) pinlerini** paylaşır.

    * **Pinoo Moto'ya USB kablosuyla bilgisayardan kod yüklerken ESP-01 modülünü soketten GEÇİCİ OLARAK ÇIKAR.**
    * Yükleme tamamlandıktan sonra USB kablosu takılı kalsa bile ESP-01'i soketine tekrar takabilirsin.
    * Aksi halde bilgisayarın karta bağlanamaz ve `avrdude: stk500_recv(): programmer is not responding` hatası alırsın!

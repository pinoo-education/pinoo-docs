---
icon: material/wifi
---

# Pinoo'yu İnternete Bağlayalım! Provisioning (Wi-Fi Bağlantısı) Nedir?

## IoT Cihazları Neye Benzer? Önce Bir Hayal Edelim...

Bir cihaz düşün…<br>
**Sensörlerle çevreyi dinliyor**,<br>
Ama...<br>
**İnternete bağlı değil.**<br>
Yani bir şeyler hissediyor ama **kimseye anlatamıyor.**

İşte tam burada devreye **Provisioning** giriyor.

***

## Provisioning Nedir? (Cihaz Yapılandırması)

Provisioning, bir IoT cihazının:

* **İnternete bağlanması**,
* **Kullanıcıya özel tanımlanması**,
* Ve doğru **bulut sunucusuna (örneğin iot.pinoo.io)** yönlendirilmesi işlemidir.

Bu tıpkı:

> Yeni aldığın bir akıllı saati ilk kez kurarken,<br>
> telefonla eşleştirmen, WiFi’ye bağlaman ve hesabına tanıtman gibi düşün.

İşte biz de şimdi **Pinoo ESP32 kartımızı** kendi internet ağımıza bağlayacağız<br>
ve **iot.pinoo.io ile tanıştıracağız.**

***

## Hedefimiz Nedir?

Bu dokümanda:

Pinoo ESP32 kartımızı **internete bağlayacağız**,<br>
iot.pinoo.io üzerinde bir **cihaz ve gösterge paneli oluşturacağız**,<br>
ve her şey hazır olduğunda, kartımızla **veri göndermeye başlayacağız.**

***

### 1. iot.pinoo.io Üzerinden Cihaz Oluşturma

!!! tip "Kartını Pinoo Kontrol Merkezi ile aktive ettin mi?"

    [Aktivasyon](activation.md) kartı iot.pinoo.io hesabına zaten bağlar ve cihazı senin için oluşturur; token da karta yazılır. Bu adımı atlayabilir, 5. adımdaki kurulum sayfasında token kutusunu boş bırakabilirsin.

1. iot.pinoo.io adresine git.
2. Giriş yaptıktan sonra **“Cihazlar”** sekmesine tıkla.
3. **Yeni cihaz ekle** butonuna bas.
4. Cihazına bir ad ver. (Örn: “Salon Kartı”)
5. Kaydettikten sonra cihaz listesinde gözükecek.

!!! info "Bilgi"

    Ayrıntılı cihaz oluşturma rehberi için [Cihaz Oluşturma](../../iot/basics/iot-pinoo-io/devices.md) rehberine bak.

Cihazın üzerine tıkla, açılan sayfada:<br>
**“Erişim şifresini kopyala”** butonuna bas.<br>
(Bu bizim kartın bulutla konuşabilmesi için ihtiyacı olan "şifre"dir.)

![](../assets/image-56.png){ loading=lazy }
![](../assets/resim6.png){ loading=lazy }

***

### 2. Gösterge Paneli Oluşturma

Gösterge paneli, cihazın gönderdiği verileri göreceğin yerdir.

1. iot.pinoo.io’da **“Gösterge Paneli”** sekmesine git.
2. Yeni bir panel oluştur (örneğin: “Ev Takibi”).
3. Panelin içine **gösterge, grafik, gösterim kutusu** gibi bileşenler ekleyebilirsin.
4. Her bileşeni, cihazındaki belirli sensör verilerine bağlayabilirsin.

!!! info "Bilgi"

    Ayrıntılı gösterge paneli oluşturma rehberi için [Gösterge Paneli Oluşturma](../../iot/basics/iot-pinoo-io/dashboards.md) rehberine bak.

***

### 3. Örnek Kodu Aç

Bu projede kodun içine **Wi-Fi adı, şifre ya da token yazılmaz**. Kart bunları ilk açılışta telefondan öğrenir. Bunu **SmartProv** kütüphanesi yapar; SmartProv ve iot.pinoo.io (ThingsBoard) kütüphaneleri **Pinoo ESP32 Boards** paketiyle birlikte gelir, ayrıca kurman gerekmez.

1. Arduino IDE'de kart olarak **Pinoo ESP32**'yi seç.
2. **Dosya > Örnekler > Pinoo Modules > Pinoo_ESP32 > IoT_Provisioning** örneğini aç.
3. **Araçlar > Partition Scheme** menüsünden **Huge APP (3MB No OTA/1MB SPIFFS)** seçeneğini seç.

Örnek, işini kolay bulasın diye **üç parçaya** bölünmüştür. Arduino IDE'de bunları pencerenin üstünde ayrı sekmeler olarak görürsün:

| Parça | Ne yapar? |
| --- | --- |
| `IoT_Provisioning.ino` | Ana dosya. Diğer parçaları sırayla çağırır. |
| `WifiKurulum` | Wi-Fi'yi ve token'ı telefondan kurar (SmartProv). |
| `IotBaglanti` | iot.pinoo.io'ya bağlanır, veri gönderir, panodan gelen komutları alır. |
| `Proje` | Modüller ve ne yapacakları. **Kendi projen için yalnız bu dosyayı değiştirmen yeterli.** |

Bağlantılar: **ışık sensörü Kapı 5**'e, **LED modülü Kapı 1**'e takılır. Kart ışık şiddetini `isikSiddeti` adıyla gönderir; panodaki bir düğme `ledKontrol` komutuyla LED'i yakıp söndürür.

??? tip "Örnek menüde yoksa"
    Örnek, Pinoo ESP32 Boards paketinin yeni sürümüyle gelir. Menüde göremiyorsan Kart Yöneticisi'nden paketi güncelle. Ya da yeni bir çizim aç, sağ üstteki **⋮** menüsünden **Yeni Sekme** ile aşağıdaki dosyaları aynı adlarla oluştur ve kodları içine yapıştır.

=== "IoT_Provisioning.ino"

    ```arduino title="IoT_Provisioning.ino"
    /**
     * @file IoT_Provisioning.ino
     * @brief Pinoo ESP32 — Wi-Fi'yi telefondan kur, iot.pinoo.io'ya bağlan.
     *
     * Kodun içine Wi-Fi adı, şifre ya da token YAZILMAZ. Kart ilk açılışta "Pinoo_XXXX" adlı bir
     * Wi-Fi ağı açar. Telefondan bu ağa bağlanınca açılan sayfada Wi-Fi'ni seçer, şifreni ve
     * iot.pinoo.io'daki cihazının erişim anahtarını (token) yazarsın. Kart bunları saklar ve
     * sonraki açılışlarda kendiliğinden bağlanır.
     *
     * Kartı Pinoo Kontrol Merkezi ile aktive ettiysen token zaten kartta kayıtlıdır: kurulum
     * sayfasında token kutusunu boş bırakabilirsin.
     *
     * Bu örnek üç parçaya bölünmüştür (Arduino IDE'de üstteki sekmeler):
     *   - WifiKurulum : Wi-Fi ve token kurulumu (SmartProv)
     *   - IotBaglanti : iot.pinoo.io bağlantısı, veri gönderme, komut alma
     *   - Proje       : Modüller ve ne yapacakları (kendi projen için burayı değiştir)
     *
     * Bağlantılar:
     *   - Işık sensörü (LDR)  → Kapı 5  (iot.pinoo.io'ya "isikSiddeti" olarak gider)
     *   - LED modülü           → Kapı 1  (iot.pinoo.io'daki "ledKontrol" komutuyla yanar/söner)
     *
     * Kartın USER LED'i kurulum durumunu gösterir: hızlı yanıp sönme = kurulum modu,
     * yavaş = bağlanıyor, sürekli = bağlandı. Kayıtlı Wi-Fi'yi silmek için kart bağlıyken
     * BOOT düğmesine 3 saniye basılı tut.
     *
     * Gerekli: Araçlar > Partition Scheme > "Huge APP (3MB No OTA/1MB SPIFFS)".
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
      projeBaslat();       // modülleri hazırla
      wifiKurulumBaslat(); // Wi-Fi kurulumunu başlat (gerekirse "Pinoo_XXXX" ağını açar)
    }

    void loop() {
      wifiKurulumGuncelle();  // kurulum sayfası ve Wi-Fi bağlantısı

      if (!wifiBagliMi()) {
        return;  // Wi-Fi yoksa iot.pinoo.io'ya bağlanmaya çalışma
      }

      if (iotBaglan(iotToken())) {  // gerekirse iot.pinoo.io'ya (yeniden) bağlan
        iotGuncelle();              // gelen komutları işle
        projeCalistir();            // ölç ve gönder
      }
    }
    ```

=== "WifiKurulum.h"

    ```cpp title="WifiKurulum.h"
    // Wi-Fi ve token kurulumu (SmartProv). / Wi-Fi and token setup (SmartProv).
    #pragma once
    #include <Arduino.h>

    void   wifiKurulumBaslat();    // setup() içinde bir kez çağır
    void   wifiKurulumGuncelle();  // loop() içinde her seferinde çağır
    bool   wifiBagliMi();          // Wi-Fi'ye bağlı mı?
    String iotToken();             // iot.pinoo.io token'ı: kurulum sayfasından ya da aktivasyondan
    ```

=== "WifiKurulum.cpp"

    ```cpp title="WifiKurulum.cpp"
    // Wi-Fi ve token kurulumu (SmartProv). / Wi-Fi and token setup (SmartProv).
    //
    // Kart, kayıtlı Wi-Fi yoksa "Pinoo_XXXX" adlı bir ağ açar. Telefondan bu ağa bağlanınca kurulum
    // sayfası açılır (açılmazsa tarayıcıda 192.168.4.1). Wi-Fi ve token orada girilir, kartta saklanır.

    #define SP_AP_PREFIX "Pinoo"  // kurulum ağının adı: Pinoo_XXXX
    #include <SmartProv.h>
    #include "WifiKurulum.h"
    #include <Preferences.h>

    // Pinoo ESP32'de durum LED'i USER LED (GPIO 13), sıfırlama düğmesi BOOT (GPIO 0).
    // SmartProv'un varsayılan LED pini (GPIO 2) bu kartta Motor 1'e bağlı olduğu için kullanılmaz.
    static const uint8_t DURUM_LED = 13;
    static const uint8_t SIFIRLAMA_DUGMESI = 0;

    static SmartProv kurulum;

    void wifiKurulumBaslat() {
      // Kurulum sayfasına iot.pinoo.io token'ı için bir kutu ekle
      kurulum.addField("iot_token", "iot.pinoo.io cihaz erişim anahtarı (token)", "Token'ı buraya yapıştır");
      kurulum.begin(SIFIRLAMA_DUGMESI, DURUM_LED);
      kurulum.onConnected([]() {
        Serial.print("Wi-Fi'ye bağlandı. IP: ");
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
    // iot.pinoo.io (ThingsBoard) bağlantısı. / Connection to iot.pinoo.io (ThingsBoard).
    #pragma once
    #include <Arduino.h>

    bool iotBaglan(const String& token);           // bağlı değilse bağlanır; bağlıysa true döner
    void iotGuncelle();                            // loop() içinde çağır: gelen komutları işler
    void iotGonder(const char* ad, float deger);   // iot.pinoo.io'ya bir değer gönderir
    ```

=== "IotBaglanti.cpp"

    ```cpp title="IotBaglanti.cpp"
    // iot.pinoo.io (ThingsBoard) bağlantısı. / Connection to iot.pinoo.io (ThingsBoard).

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

    // iot.pinoo.io'daki panodan gelen komutlar. Komut adları Proje.h'de tanımlıdır.
    static RPC_Response ledKomutu(const RPC_Data& veri) {
      bool ac = veri.as<bool>();
      ledKomutuGeldi(ac);  // ne yapılacağı Proje.cpp'de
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
        return false;  // kurulum sayfasında token girilmemiş
      }
      if (millis() - sonDeneme < 3000) {
        return false;  // başarısız denemeden sonra biraz bekle
      }
      sonDeneme = millis();

      Serial.println("iot.pinoo.io'ya bağlanılıyor...");
      if (!tb.connect(SUNUCU, token.c_str(), PORT)) {
        Serial.println("Bağlanamadı. Token'ı kontrol et (BOOT'a 3 sn basılı tutup kurulumu yenileyebilirsin).");
        return false;
      }
      tb.RPC_Subscribe(komutlar.cbegin(), komutlar.cend());
      Serial.println("iot.pinoo.io'ya bağlandı!");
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
    // Projenin kendisi: modüller ve ne yapacakları. / The project itself: modules and what they do.
    #pragma once
    #include <Arduino.h>

    void projeBaslat();               // setup() içinde: modülleri hazırla
    void projeCalistir();             // loop() içinde: ölç ve gönder
    void ledKomutuGeldi(bool ac);     // iot.pinoo.io'dan "ledKontrol" komutu gelince çağrılır
    ```

=== "Proje.cpp"

    ```cpp title="Proje.cpp"
    // Projenin kendisi: modüller ve ne yapacakları. / The project itself: modules and what they do.
    // Kendi projen için yalnız bu dosyayı değiştirmen yeterli.

    #include <Pinoo.h>
    #include "Proje.h"
    #include "IotBaglanti.h"

    Pinoo_Ldr isikSensoru(DOOR5);  // Işık sensörü Kapı 5'te (Wi-Fi açıkken DOOR5, 8 ya da 9 kullan)
    Pinoo_Led led(DOOR1);          // LED Kapı 1'de

    static unsigned long sonGonderim = 0;

    void projeBaslat() {
      isikSensoru.begin();
      led.begin();
    }

    void projeCalistir() {
      // 2 saniyede bir ışık şiddetini gönder
      if (millis() - sonGonderim < 2000) {
        return;
      }
      sonGonderim = millis();

      int isikSiddeti = isikSensoru.getLightPercentage();  // 0-100
      iotGonder("isikSiddeti", isikSiddeti);
      Serial.print("Işık şiddeti: %");
      Serial.println(isikSiddeti);
    }

    void ledKomutuGeldi(bool ac) {
      if (ac) led.turnOn(); else led.turnOff();
      Serial.println(ac ? "LED yandı" : "LED söndü");
    }
    ```

***

### 4. Kodu Karta Yükle

Kartı bilgisayara tak, doğru portu seç ve **Yükle** düğmesine bas. Yükleme bitince **Seri Monitör**'ü **115200** baud hızında açarsan kartın ne yaptığını görebilirsin.

***

### 5. Kartı Wi-Fi'ye Bağlama (Provisioning Zamanı!)

Şimdi kartı **ilk kez internete tanıtacağız.**

1. Kart açıldığında kayıtlı bir Wi-Fi bulamaz ve **kurulum moduna** geçer. Kartın **USER LED**'i hızlı hızlı yanıp söner.
2. Telefonunun Wi-Fi listesine bak. **"Pinoo_"** ile başlayan bir ağ göreceksin (örneğin `Pinoo_3A7F`). Bu ağa bağlan.
3. Telefonda kurulum sayfası kendiliğinden açılır. Açılmazsa tarayıcıda **192.168.4.1** adresine git.
4. Listeden evinin ya da okulunun Wi-Fi ağını seç ve şifresini yaz.
5. **iot.pinoo.io cihaz erişim anahtarı (token)** kutusuna, 1. adımda kopyaladığın erişim anahtarını yapıştır.
6. Kaydet. Kart Wi-Fi'ye bağlanır; USER LED önce yavaş yanıp söner, bağlanınca sürekli yanar.

Artık kart her açılışta bu bilgileri hatırlar ve kendiliğinden bağlanır. Seri Monitör'de `iot.pinoo.io'ya bağlandı!` yazısını görünce iot.pinoo.io'daki panoda ışık şiddetini görmeye başlarsın.

!!! tip "Wi-Fi'yi ya da token'ı değiştirmek"
    Kart Wi-Fi'ye bağlıyken **BOOT** düğmesine **3 saniye** basılı tut. Kayıtlı bilgiler silinir ve kart yeniden kurulum moduna geçer.

***

### Provisioning’in Gerçek Hayattaki Önemi

Provisioning işlemi, cihazın:

* **Kime ait olduğunu bilmesi**,
* **Hangi ağa bağlanacağını öğrenmesi**,
* Ve **doğru platforma veri göndermeyi öğrenmesi** demektir.

Tıpkı bir çalışanın işe başladığında:

* Kimlik alması,
* Ofis ağlarına bağlanması,
* Görev tanımı yapılması gibi.

**Cihaz da internete "kabul edilir" hale gelir.**


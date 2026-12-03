---
icon: material/shield-check-outline
---

# Pinoo ESP32 Aktivasyonu

### Aktivasyon nedir?

Aktivasyon, Pinoo ESP32'ni **iot.pinoo.io hesabına bağlama** işlemidir. **Pinoo Kontrol Merkezi** uygulaması bunu senin için yapar:

* Kartın seri numarasını okur,
* Kartı e-posta adresine bağlar ve iot.pinoo.io'da cihazını oluşturur,
* Cihazın **anahtarını (token)** kartın belleğine yazar.

Aktivasyondan sonra IoT örnekleri token'ı kartın belleğinden kendileri okur. Token'ı kopyalayıp yapıştırman gerekmez.

!!! info "Aktivasyon Bluetooth ile yapılır"
    Uygulama karta ESP32'nin **dahili Bluetooth'u** ile bağlanır. Wi-Fi aktivasyonda kullanılmaz; Wi-Fi yalnız verileri iot.pinoo.io'ya göndermek içindir.

### Neler gerekli?

* Pinoo ESP32 ve USB kablosu
* Arduino IDE ve Pinoo kart paketi
* Bluetooth'u olan bir telefon ya da bilgisayar
* **Pinoo Kontrol Merkezi**: telefon uygulaması ya da bilgisayarda **Chrome** veya **Edge** ile açılan [web sürümü](https://pinoo-education.github.io/pinoo-control-center/) (Firefox ve Safari tarayıcıda Bluetooth desteklemez)
* E-postalarını okuyabildiğin bir e-posta adresi

<div class="pinoo-steps" markdown>

### Aktivasyon yazılımını yükle

Arduino IDE'de **Dosya > Örnekler > Pinoo Modules > Pinoo\_ESP32 > PCC\_Activation** örneğini aç ve karta yükle. Kodun tamamı bu sayfanın sonunda.

Yükleme bitince **Seri Port Ekranı**'nı 115200 baud ile açarsan kartın seri numarasını ve Bluetooth adını görürsün.

### Pinoo Kontrol Merkezi'ni aç

Uygulamanın ana sayfasında **Kart Aktivasyonu**'na dokun. "Hangi kartı etkinleştiriyorsun?" sorusunda **Pinoo ESP32**'yi seç ve **Devam**'a bas.

### Karta bağlan

**Kartı seç** düğmesine bas. Açılan listede kart **Pinoo-XXXX** adıyla görünür (XXXX, seri numarasının son 4 hanesidir); onu seç.

Bağlantı kurulunca uygulama kartın **seri numarasını** gösterir. **Devam**'a bas.

### E-posta adresini yaz

E-posta adresini yaz ve **Kod gönder**'e bas. Bu adrese 6 haneli bir doğrulama kodu gelir. Gelmezse istenmeyen (spam) klasörüne bak.

### Kodu gir

6 haneli kodu yaz ve **Etkinleştir**'e bas. Kodun süresi dolarsa **Yeni kod gönder** ile yenisini isteyebilirsin.

### Anahtar karta yazılır

Uygulama token'ı karta kaydeder. Bu sırada **kartı kapatma**. "Kart ... hesabına bağlandı ve anahtar karta yazıldı" yazısını görünce aktivasyon tamamdır.

</div>

### Aktivasyondan sonra

1. Karta [Wi-Fi Bağlantısı (Provisioning)](wifi-provisioning.md) sayfasındaki **IoT\_Provisioning** örneğini ya da ThingsBoard örneğini yükle. Yeni yazılım yüklense de token kartın belleğinde kalır.
2. Wi-Fi kurulum sayfasında evinin Wi-Fi ağını seç ve şifresini yaz. **Token kutusunu boş bırak.**
3. [iot.pinoo.io](https://iot.pinoo.io)'ya aktivasyonda kullandığın e-postayla giriş yap. Giriş bilgileri e-postana gönderilir. **Varlıklar > Cihazlar** sayfasında kartının **Durum** sütununda **Aktif** yazmalı.

### Sorun giderme

| Sorun | Ne yapmalı? |
|---|---|
| Listede **Pinoo-XXXX** görünmüyor | Karta PCC\_Activation yüklü mü, kontrol et. Kartın USB'den güç aldığından emin ol. Tarayıcıda Chrome ya da Edge kullan. |
| "Kart seri numarasını göndermedi" | Karta PCC\_Activation yüklü olmayabilir. 1. adımı yeniden yap. |
| "Bu kart başka bir hesaba bağlı" | Kart daha önce başka bir e-postayla aktive edilmiş. **Evet, bu hesaba taşı** dersen eski hesaptaki bağlantı ve eski token çalışmaz. |
| "Bu e-posta başka bir karta bağlı" | Her e-posta tek bir karta bağlanır. Başka bir e-posta adresi dene. |
| Panelde cihaz **Pasif** görünüyor | IoT örneğini yükleyip Wi-Fi'ı kurduğundan emin ol. Seri Port Ekranı'ndaki mesajlara bak. |

### Aktivasyon kodu

??? example "PCC_Activation.ino (kodun tamamı)"

    ```arduino title="PCC_Activation.ino"
    /**
     * @file PCC_Activation.ino
     * @brief Pinoo ESP32 — Pinoo Kontrol Merkezi (PCC) ile kart aktivasyonu.
     *
     * Bu yazılım yüklüyken Pinoo Kontrol Merkezi karta Bluetooth (BLE) ile bağlanır,
     * kartın seri numarasını okur, kartı e-posta hesabına bağlar ve iot.pinoo.io
     * anahtarını (cihaz token'ı) karta yazar. Aktivasyondan sonra IoT_Provisioning ya da
     * ThingsBoard örneğini yükle: token'ı kartın belleğinden kendileri okur.
     * Wi-Fi aktivasyonda kullanılmaz; yalnız IoT verisi göndermek içindir.
     *
     * Kart "Pinoo-XXXX" adıyla görünür. BLE servisi Nordic UART (6E400001-...).
     * Komutlar '#' ile biter:
     *   Z#         -> Z<seri>#      seri = eFuse MAC, 12 büyük harf hex
     *   K<token>#  -> KOK# / KERR#  token'ı kalıcı belleğe (NVS) yazar
     *   K?#        -> K1# / K0#     kartta token var mı
     *
     * Token iki yere yazılır:
     *   a) Preferences "pinoo" / "iot_token" (ThingsBoard örneği buradan okur)
     *   b) SmartProv'un "iot_token" alanı (IoT_Provisioning örneği buradan okur)
     *
     * Board activation with the Pinoo Control Center app over Bluetooth: the app reads
     * the board serial, links the board to your account and writes the iot.pinoo.io
     * device token to the board. Then upload IoT_Provisioning or ThingsBoard.
     */

    #include <Arduino.h>
    #include <BLE.h>
    #include <Preferences.h>

    BLEStream ble;
    String gelen;
    String seri;

    String seriNumarasi() {
      uint64_t mac = ESP.getEfuseMac();  // bayt sırası: ilk bayt en düşük 8 bitte
      char buf[13];
      for (int i = 0; i < 6; i++) {
        sprintf(buf + i * 2, "%02X", (uint8_t)(mac >> (8 * i)));
      }
      buf[12] = '\0';
      return String(buf);
    }

    // ------------------------------------------------------------------ token

    bool smartProvAlaninaYaz(const String& token) {
      // SmartProv alanları "smartprov" ad alanında fk<i>/fv<i>/ff<i> olarak durur (en çok 4).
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
      smartProvAlaninaYaz(token);  // olmazsa da ana kayıt yeterli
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

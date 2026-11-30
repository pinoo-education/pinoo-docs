---
icon: material/home-automation
---

# Eşyaları Pinoo ile Akıllı Hale Getirelim!

Pinoo ile eşyaları akıllı hale getirmek oldukça basittir. ESP32 tabanlı bu platform, sensörler ve modüller aracılığıyla günlük cihazlarınızı programlanabilir hale getirmenizi sağlar. Peki nasıl?

## Röle Nedir? Ne İşe Yarar?

### Röleyi Bir Anahtar Gibi Düşün

Röle (relay), elektriksel olarak **açılıp kapanabilen bir anahtardır**.<br>
Ama bu anahtarı **elle değil**, **kodla ya da sinyalle** açarsın.

> Yani: “Pinoo, elektrik verirse ➝ röle çalışır ➝ bağlı cihaz açılır.”

Bir rölenin üstünde genelde 3 vida terminali olur:

* **COM (Common)**: Ortak giriş hattı
* **NO (Normally Open)**: Normalde açık (devre kapatıldığında çalışır)
* **NC (Normally Closed)**: Normalde kapalı (devre kapatıldığında kapanır)

### Ne İşe Yarar?

* Lambayı açıp kapatmak
* Su motorunu çalıştırmak
* Sireni çaldırmak
* Kombiyi uzaktan tetiklemek

Kısaca: **Düşük voltajla yüksek voltajlı bir cihazı kontrol edebilmeni sağlar.**

***

## Röleyi iot.pinoo.io Üzerinden Kontrol Edelim

Şimdi röleyi **Pinoo ESP32 kartı** ile **internete bağlayacağız**<br>
ve **iot.pinoo.io üzerinden uzaktan açıp kapatacağız.**

### Gerekli Malzemeler

* 1 adet Pinoo ESP32 kartı
* 1 adet röle modülü
* Bağlantı kabloları
* Arduino IDE (yüklü)
* iot.pinoo.io hesabı

***

## Röle Modülü Üzerindeki Pinler ve Ne İşe Yararlar?

#### Yük (kontrol edilecek cihaz için bağlantı pinleri):

| Pin Adı                  | Görevi                                                |
| ------------------------ | ----------------------------------------------------- |
| C **(Common)**           | Ortak uç, enerji girişidir                            |
| **NO (Normally Open)**   | Röle aktif olunca kapanan uç (cihaz buraya bağlanır)  |
| **NC (Normally Closed)** | Röle pasifken kapalı olan uç (genellikle kullanılmaz) |

***

## Röle Nasıl Bağlanır? (Adım Adım)

### Kablonun bir ucunu röleye diğer ucunu 1. kapıya bağlayalım.
![](../assets/sema-3.png){ width="375" loading=lazy }
Bu bağlantılar sayesinde ESP32, röleye “aç/kapa” sinyali gönderebilir.

***

### Röle - Kontrol Edilecek Cihaz Bağlantısı

> Örnek: 220V lambayı aç/kapatmak istiyorsun

#### Güvenlik uyarısı ⚠️

Eğer 220V cihaz bağlıyorsan mutlaka **izole röle modülü kullan** ve **uzman gözetiminde çalış**.

| Röle Ucu | Kablo Bağlantısı                       |
| -------- | -------------------------------------- |
| C        | Elektrik kaynağından gelen güç kablosu |
| **NO**   | Lambaya giden kablo                    |

Röle enerjilendiğinde devre kapanır → **lamba yanar**<br>
Röle devre dışıysa → **lamba kapanır**

***

### iot.pinoo.io Üzerinde Gösterge Paneli Oluşturma

1. **iot.pinoo.io** adresine gidin ve giriş yapın.
2. **Cihazlar** sekmesinden bir cihaz oluşturun (Örn: Röle Kartı).
3. **Gösterge Paneli** sekmesine gidin → yeni bir panel oluşturun.
4. Panelin içine bir **Switch** bileşeni ekleyin.

!!! info "Bilgi"

    Gösterge paneli oluşturmak için [Gösterge Paneli Oluşturma](../../iot/basics/iot-pinoo-io/dashboards.md) rehberine gözatın.

![](../assets/image-91.png){ loading=lazy }

#### Switch Ayarları:

* **Initial state**: `Turn on`, `Turn off`
* **Method name**: `roleKontrol`
* **Cihaz**: Röle Kartı (oluşturduğun cihaz)
* **Kaydet** butonuna basın

***

## Yüklenecek Kod

!!! warning "Yüklemeden önce: Huge APP"
    Wi-Fi ve iot.pinoo.io kütüphaneleri büyük olduğu için kod varsayılan alana zor sığar. Arduino IDE'de **Araçlar > Partition Scheme** menüsünden **Huge APP (3MB No OTA/1MB SPIFFS)** seçeneğini seç. Seçmezsen "Sketch too big" hatası alabilirsin.

```arduino
#include <Pinoo.h>
#include <WiFi.h>
#include <Arduino_MQTT_Client.h>
#include <ThingsBoard.h>

// ---- Bu üç satırı kendi bilgilerinle değiştir ----
const char* WIFI_ADI   = "Wi-Fi Adınız";
const char* WIFI_SIFRE = "Wi-Fi Şifreniz";
const char* TOKEN      = "Cihaz Token";   // iot.pinoo.io'daki cihazının erişim anahtarı
// ---------------------------------------------------

const char* SUNUCU = "iot.pinoo.io";
const uint16_t PORT = 1883;

// Röle Kapı 1'de. Röle de LED gibi açılıp kapanır, bu yüzden Pinoo_Led ile sürülür.
Pinoo_Led role(DOOR1);

WiFiClient wifiIstemcisi;
Arduino_MQTT_Client mqttIstemcisi(wifiIstemcisi);
ThingsBoard tb(mqttIstemcisi);

// Panodaki düğme (Switch) bu fonksiyonu çağırır
RPC_Response roleKontrol(const RPC_Data &veri) {
  bool ac = veri.as<bool>();
  if (ac) role.turnOn(); else role.turnOff();
  Serial.println(ac ? "Röle açıldı" : "Röle kapandı");
  return RPC_Response("status", ac);
}

const std::array<RPC_Callback, 1U> komutlar = {
  RPC_Callback{ "roleKontrol", roleKontrol }
};

void wifiyeBaglan() {
  Serial.print("Wi-Fi'ye bağlanılıyor");
  WiFi.begin(WIFI_ADI, WIFI_SIFRE);
  while (WiFi.status() != WL_CONNECTED) {
    delay(500);
    Serial.print(".");
  }
  Serial.println(" bağlandı!");
}

bool sunucuyaBaglan() {
  Serial.println("iot.pinoo.io'ya bağlanılıyor...");
  if (!tb.connect(SUNUCU, TOKEN, PORT)) {
    Serial.println("Bağlanamadı. TOKEN'ı kontrol et.");
    return false;
  }
  tb.RPC_Subscribe(komutlar.cbegin(), komutlar.cend());  // panodan gelen komutları dinle
  Serial.println("iot.pinoo.io'ya bağlandı!");
  return true;
}

void setup() {
  Serial.begin(115200);
  role.begin();
  wifiyeBaglan();
}

void loop() {
  // Bağlantı koptuysa yeniden bağlan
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

### SSID, Şifre ve Token Bilgilerini Girin

Kodun başındaki şu alanları kendi bilgilerinize göre değiştirin:

```arduino
const char* WIFI_ADI   = "evinizin_wifi_adi";
const char* WIFI_SIFRE = "wifi_şifreniz";
const char* TOKEN      = "iot.pinoo.io'dan aldığınız erişim şifresi";
```

Token'ı iot.pinoo.io'da cihazınızın üzerine tıklayıp **“Erişim şifresini kopyala”** diyerek alabilirsiniz.

!!! info "Pinoo SDK gerekli"
    Kod Pinoo SDK'yı kullanır. Kurulu değilse [Arduino IDE kurulumu](../quick-start/install.md) sayfasındaki adımları izle. Arduino IDE'de kart olarak **Pinoo ESP32** seçili olmalı.

***

### Son Adım: Kodu Yükleyin ve Test Edin

1. Arduino IDE'den doğru portu seçin.
2. **Yükle (Upload)** butonuna basın.
3. Kart açıldığında seri monitörden bağlantının kurulduğunu göreceksiniz.
4. iot.pinoo.io gösterge paneline gidin.
5. **Switch butonunu açıp kapatın.**
6. Rölenin “tık” sesi geliyorsa ve bağlı cihaz açılıp kapanıyorsa: HER ŞEY TAMAM!

***

### Sonuç

Artık ne oldu?

* Röle **internete bağlandı**
* iot.pinoo.io üzerinden **uzaktan kontrol edilebiliyor**
* Gerçek dünya ile dijital dünya arasında bir **köprü kurdun**

İstersen röleye bir **lamba**, **sulama sistemi**, **siren**, ya da başka bir cihaz bağlayarak uzaktan yönetebilirsin.


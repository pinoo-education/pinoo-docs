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

```cpp
#include <WiFi.h>
#include <Arduino_MQTT_Client.h>
#include <ThingsBoard.h>

// Wi-Fi ve ThingsBoard ayarları
constexpr char WIFI_SSID[] = "SSID";
constexpr char WIFI_PASSWORD[] = "PASS";
constexpr char TOKEN[] = "token";
constexpr char THINGSBOARD_SERVER[] = "iot.pinoo.io";
constexpr uint16_t THINGSBOARD_PORT = 1883U;
constexpr uint32_t MAX_MESSAGE_SIZE = 2048U;
constexpr uint32_t SERIAL_DEBUG_BAUD = 115200U;

// Donanım pinleri
#define ROLE_PIN 16

// Bağlantılar
WiFiClient wifiClient;
Arduino_MQTT_Client mqttClient(wifiClient);
ThingsBoardSized<32> tb(mqttClient, MAX_MESSAGE_SIZE);

// Fonksiyon prototipleri
void initWiFi();
bool reconnect();
RPC_Response roleKontrol(const RPC_Data &data);

// RPC tanımları
const std::array<RPC_Callback, 12U> callbacks = {
  RPC_Callback{ "roleKontrol", roleKontrol }
};

// Hareket değişimini izlemek için değişken
bool previousMotionState = false;

void setup() {
  Serial.begin(SERIAL_DEBUG_BAUD);
  pinMode(ROLE_PIN, OUTPUT);

  delay(1000);
  initWiFi();

  if (!tb.connect(THINGSBOARD_SERVER, TOKEN, THINGSBOARD_PORT)) {
    Serial.println("ThingsBoard bağlantısı başarısız.");
    while (true);
  }

  if (!tb.RPC_Subscribe(callbacks.cbegin(), callbacks.cend())) {
    Serial.println("RPC aboneliği başarısız.");
    while (true);
  }

  Serial.println("Sistem hazır.");
}

void loop() {
  if (!reconnect()) {
    return;
  }

  tb.loop();
  delay(100); // CPU'yu yormamak için küçük gecikme
}

// WiFi bağlantısı başlat
void initWiFi() {
  Serial.print("WiFi bağlanıyor...");
  WiFi.begin(WIFI_SSID, WIFI_PASSWORD);
  while (WiFi.status() != WL_CONNECTED) {
    delay(500);
    Serial.print(".");
  }
  Serial.println("\nWiFi bağlandı!");
  Serial.println(WiFi.localIP());
}

// WiFi yeniden bağlantı kontrolü
bool reconnect() {
  if (WiFi.status() != WL_CONNECTED) {
    initWiFi();
  }
  return WiFi.status() == WL_CONNECTED;
}

// roleKontrol RPC metodu
RPC_Response roleKontrol(const RPC_Data &data) {
  int dataInt = data;
  digitalWrite(ROLE_PIN, dataInt == 1 ? HIGH : LOW);
  return RPC_Response("status", dataInt);
}
```

***

### SSID, Şifre ve Token Bilgilerini Girin

Kodun başındaki şu alanları kendi bilgilerinize göre değiştirin:

```cpp
constexpr char WIFI_SSID[] = "evinizin_wifi_adi";
constexpr char WIFI_PASSWORD[] = "wifi_şifreniz";
constexpr char TOKEN[] = "iot.pinoo.io'dan aldığınız erişim şifresi";
```

Token'i iot.pinoo.io'da cihazınızın üzerine tıklayıp<br>
&#xNAN;**“Erişim Şifresini Kopyala”** diyerek alabilirsiniz.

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


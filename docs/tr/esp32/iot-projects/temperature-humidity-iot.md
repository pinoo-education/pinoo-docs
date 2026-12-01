---
icon: material/cloud-upload
---

# Sıcaklık ve Nemi iot.pinoo.io'da Gösterelim

Bu dokümanda Pinoo kartımıza bağlı olan sıcaklık ve nem sensöründen gelen veriyi iot.pinoo.io üzerinde göstereceğiz.



## Sıcaklık ve Nem Sensörü Nedir?

Sıcaklık ve nem sensörleri, ortamın sıcaklık ve nem seviyelerini ölçen elektronik cihazlardır. Bu sensörler, genellikle dijital veya analog sinyaller üreterek cihazlara veri aktarır ve çevresel koşulların izlenmesini sağlar. Birçok uygulamada, özellikle iklim izleme, hava durumu istasyonu, sera otomasyonu gibi alanlarda yaygın olarak kullanılır.



**1. Adım: Modülü Bağlama**

Sıcaklık ve nem sensörünü Pinoo ESP32'nin **Kapı 1**'e bağlayalım. (Kapı 1, 2, 3, 4, 6, 7 ya da 8 da olur; o zaman koddaki `DOOR1` ifadesini değiştir.)

!!! info "Pinoo SDK gerekli"
    Kod Pinoo SDK'yı kullanır. Kurulu değilse [Arduino IDE kurulumu](../quick-start/install.md) sayfasındaki adımları izle.

**2. Adım: Kodu Yükleme**

Aşağıdaki kodu Arduino IDE'ye yapıştıralım. En üstteki üç satıra Wi-Fi adını, Wi-Fi şifreni ve iot.pinoo.io'daki cihazının **TOKEN**'ını yazalım. Sonra kodu karta yükleyelim.

!!! warning "Yüklemeden önce: Huge APP"
    Wi-Fi ve iot.pinoo.io kütüphaneleri büyük olduğu için kod varsayılan alana zor sığar. Arduino IDE'de **Araçlar > Partition Scheme** menüsünden **Huge APP (3MB No OTA/1MB SPIFFS)** seçeneğini seç. Seçmezsen "Sketch too big" hatası alabilirsin.

Kart ölçtüğü değeri 2 saniyede bir iot.pinoo.io'ya gönderir. Gönderilen veri adı (data key) `sicaklik` ve `nem`. Panoda bu adı kullanacağız.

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
const unsigned long GONDERME_ARALIGI = 2000;  // milisaniye

Pinoo_TempHumidity dht(DOOR1);   // Sıcaklık-nem sensörü Kapı 1'de

WiFiClient wifiIstemcisi;
Arduino_MQTT_Client mqttIstemcisi(wifiIstemcisi);
ThingsBoard tb(mqttIstemcisi);

unsigned long sonGonderim = 0;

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
  Serial.println("iot.pinoo.io'ya bağlandı!");
  return true;
}

void setup() {
  Serial.begin(115200);
  dht.begin();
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

  // Her 2 saniyede bir ölç ve gönder
  if (millis() - sonGonderim < GONDERME_ARALIGI) return;
  sonGonderim = millis();

  if (!dht.read()) {
    Serial.println("Sensör okunamadı, kabloyu kontrol et.");
    return;
  }
  float sicaklik = dht.getTemperature();
  float nem = dht.getHumidity();
  Serial.print("Sıcaklık: ");
  Serial.print(sicaklik);
  Serial.print(" °C   Nem: %");
  Serial.println(nem);
  tb.sendTelemetryData("sicaklik", sicaklik);
  tb.sendTelemetryData("nem", nem);
}
```

Seri Port Ekranı'nı **115200** baud hızında açarsan bağlantı adımlarını ve ölçülen değerleri görebilirsin.

**3. Adım: Değeri Panoda Gösterme**

Seri Port Ekranı'nı **115200** baud hızında açarsan bağlantı adımlarını ve ölçülen değerleri görebilirsin.

**3. Adım: Değeri Panoda Gösterme**

“Edit Mode” düğmesine ve ardından ”Add widget” düğmesine basalım. Cards kısmından “Simple value and chart card” nesnesini seçelim.

![](../assets/image-48.png){ loading=lazy }

![](../assets/image-50.png){ loading=lazy }

![](../assets/image-51.png){ loading=lazy }

Sıcaklık için bu ayarları yapalım.

![](../assets/image-52.png){ loading=lazy }

Nem için bu ayarları yapalım.

Kaydet’e bastığımızda değerleri canlı olarak görüyorsanız işlem tamamdır.


---
icon: material/cloud-upload
---

# Mesafeyi iot.pinoo.io'da Gösterelim

Bu dökümanda Pinoo kartımıza bağlı olan mesafe sensöründen gelen veriyi iot.pinoo.io üzerinde göstereceğiz.

## Ultrasonik Mesafe Sensörü Nedir?

Ultrasonik mesafe sensörleri, ses dalgaları kullanarak bir nesneye olan mesafeyi ölçen cihazlardır. Çalışma prensibi, ses dalgalarının bir nesneye gönderilmesi ve bu dalgaların nesneden yansıyarak geri dönmesini ölçme esasına dayanır. Geri dönen dalgaların süresi, mesafe hesaplamasında kullanılır. Bu sensörler; robotik uygulamalar, otomasyon sistemleri ve engel tespiti gibi alanlarda yaygın olarak kullanılır.



**1. Adım: Modülü Bağlama**

Ultrasonik mesafe sensörünü Pinoo ESP32'nin **Kapı 3**'e bağlayalım. (Kapı 3, 4 ya da 8 da olur; o zaman koddaki `DOOR3` ifadesini değiştir.)

!!! info "Pinoo SDK gerekli"
    Kod Pinoo SDK'yı kullanır. Kurulu değilse [Arduino IDE kurulumu](../quick-start/install.md) sayfasındaki adımları izle.

**2. Adım: Kodu Yükleme**

Aşağıdaki kodu Arduino IDE'ye yapıştıralım. En üstteki üç satıra Wi-Fi adını, Wi-Fi şifreni ve iot.pinoo.io'daki cihazının **TOKEN**'ını yazalım. Sonra kodu karta yükleyelim.

!!! warning "Yüklemeden önce: Huge APP"
    Wi-Fi ve iot.pinoo.io kütüphaneleri büyük olduğu için kod varsayılan alana zor sığar. Arduino IDE'de **Araçlar > Partition Scheme** menüsünden **Huge APP (3MB No OTA/1MB SPIFFS)** seçeneğini seç. Seçmezsen "Sketch too big" hatası alabilirsin.

Kart ölçtüğü değeri 1 saniyede bir iot.pinoo.io'ya gönderir. Gönderilen veri adı (data key) `mesafe`. Panoda bu adı kullanacağız.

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
const unsigned long GONDERME_ARALIGI = 1000;  // milisaniye

Pinoo_DistanceSensor mesafeSensoru(DOOR3);   // Mesafe sensörü Kapı 3'te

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
  mesafeSensoru.begin();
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

  // Her 1 saniyede bir ölç ve gönder
  if (millis() - sonGonderim < GONDERME_ARALIGI) return;
  sonGonderim = millis();

  float mesafe = mesafeSensoru.getDistance();  // santimetre
  if (mesafe < 0) {
    Serial.println("Ölçüm yok: önünde cisim yok ya da çok uzakta.");
    return;
  }
  Serial.print("Mesafe: ");
  Serial.print(mesafe);
  Serial.println(" cm");
  tb.sendTelemetryData("mesafe", mesafe);
}
```

Seri Port Ekranı'nı **115200** baud hızında açarsan bağlantı adımlarını ve ölçülen değerleri görebilirsin.

**3. Adım: Değeri Panoda Gösterme**

Seri Port Ekranı'nı **115200** baud hızında açarsan bağlantı adımlarını ve ölçülen değerleri görebilirsin.

**3. Adım: Değeri Panoda Gösterme**

“Edit Mode” düğmesine ve ardından ”Add widget” düğmesine basalım. Cards kısmından “Simple value and chart card” nesnesini seçelim.

![](../assets/image-35.png){ width="224" loading=lazy }

![](../assets/image-37.png){ width="226" loading=lazy }

Ayarları yapalım. Ardından “Ekle” düğmesine basalım.

![](../assets/image-38.png){ loading=lazy }

Kaydet’e bastığımızda değerleri canlı olarak görüyorsanız işlem tamamdır.


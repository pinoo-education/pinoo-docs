---
icon: material/cloud-upload
---

# Işık Seviyesini iot.pinoo.io'da Gösterelim

Bu dökümanda Pinoo kartımıza bağlı olan LDR ışık şiddeti sensöründen gelen veriyi iot.pinoo.io üzerinde göstereceğiz.



## LDR Sensörü Nedir?

LDR (Light Dependent Resistor) sensörü, ışık şiddetine bağlı olarak direnci değişen bir elektronik bileşendir. Üzerine düşen ışık miktarı arttığında direnci azalır, azaldığında ise arttır. Bu özellik, LDR sensörlerini çevresel ışık seviyelerini algılamak için ideal hale getirir. LDR sensörleri, otomatik aydınlatma sistemleri, akıllı cihazlar ve çeşitli ölçüm uygulamalarında sıkça kullanılmaktadır.

**1. Adım: Modülü Bağlama**

Işık şiddeti sensörünü (LDR) Pinoo ESP32'nin **Kapı 5**'e bağlayalım. (Kapı 5, 8 ya da 9 da olur; o zaman koddaki `DOOR5` ifadesini değiştir.)

!!! info "Pinoo SDK gerekli"
    Kod Pinoo SDK'yı kullanır. Kurulu değilse [Arduino IDE kurulumu](../quick-start/install.md) sayfasındaki adımları izle.

**2. Adım: Kodu Yükleme**

Aşağıdaki kodu Arduino IDE'ye yapıştıralım. En üstteki üç satıra Wi-Fi adını, Wi-Fi şifreni ve iot.pinoo.io'daki cihazının **TOKEN**'ını yazalım. Sonra kodu karta yükleyelim.

!!! warning "Yüklemeden önce: Huge APP"
    Wi-Fi ve iot.pinoo.io kütüphaneleri büyük olduğu için kod varsayılan alana zor sığar. Arduino IDE'de **Araçlar > Partition Scheme** menüsünden **Huge APP (3MB No OTA/1MB SPIFFS)** seçeneğini seç. Seçmezsen "Sketch too big" hatası alabilirsin.

Kart ölçtüğü değeri 2 saniyede bir iot.pinoo.io'ya gönderir. Gönderilen veri adı (data key) `isikSiddeti`. Panoda bu adı kullanacağız.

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

Pinoo_Ldr isikSensoru(DOOR5);   // Işık sensörü Kapı 5'te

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
  isikSensoru.begin();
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

  int isikSiddeti = isikSensoru.getLightPercentage();  // 0-100 arası
  Serial.print("Işık şiddeti: %");
  Serial.println(isikSiddeti);
  tb.sendTelemetryData("isikSiddeti", isikSiddeti);
}
```

Seri Port Ekranı'nı **115200** baud hızında açarsan bağlantı adımlarını ve ölçülen değerleri görebilirsin.

**3. Adım: Değeri Panoda Gösterme**

Seri Port Ekranı'nı **115200** baud hızında açarsan bağlantı adımlarını ve ölçülen değerleri görebilirsin.

**3. Adım: Değeri Panoda Gösterme**

“Edit Mode” düğmesine ve ardından ”Add widget” düğmesine basalım. Cards kısmından “Simple value and chart card” nesnesini seçelim.

![](../assets/image-42.png){ width="224" loading=lazy }

![](../assets/image-43.png){ width="226" loading=lazy }

![](../assets/image-54.png){ loading=lazy }

Gelen ekranda oluşturduğunuz cihazı seçin ve “Data key” kısmını “isikSiddeti” olarak değiştirip ekleye basın. Dilerseniz özelleştirme yapabilirsiniz.

![](../assets/image-55.png){ loading=lazy }

Kaydet’e bastığımızda değerleri canlı olarak görüyorsanız işlem tamamdır.


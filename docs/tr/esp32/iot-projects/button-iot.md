---
icon: material/cloud-upload
---

# Butonla iot.pinoo.io'ya Veri Gönderelim

Bu dökümanda Pinoo kartımıza bağlı olan butondan gelen veriyi iot.pinoo.io üzerinde göstereceğiz.



## **Buton Nedir?**

Buton, bir elektrik devresinde akımı başlatmak veya durdurmak için kullanılan basit bir anahtardır. Genellikle basıldığında iki temas noktası arasında elektrik bağlantısı kurarak devreyi tamamlar veya keser. Elektronik projelerde sıkça kullanılan butonlar, kullanıcının fiziksel bir hareketle devre üzerinde etkileşimde bulunmasını sağlar.

**1. Adım: Modülü Bağlama**

Buton modülünü Pinoo ESP32'nin **Kapı 2**'ye bağlayalım. (Kapı 1-9 arasındaki herhangi bir kapı da olur; o zaman koddaki `DOOR2` ifadesini değiştir.)

!!! info "Pinoo SDK gerekli"
    Kod Pinoo SDK'yı kullanır. Kurulu değilse [Arduino IDE kurulumu](../quick-start/install.md) sayfasındaki adımları izle.

**2. Adım: Kodu Yükleme**

Aşağıdaki kodu Arduino IDE'ye yapıştıralım. En üstteki üç satıra Wi-Fi adını, Wi-Fi şifreni ve iot.pinoo.io'daki cihazının **TOKEN**'ını yazalım. Sonra kodu karta yükleyelim.

!!! warning "Yüklemeden önce: Huge APP"
    Wi-Fi ve iot.pinoo.io kütüphaneleri büyük olduğu için kod varsayılan alana zor sığar. Arduino IDE'de **Araçlar > Partition Scheme** menüsünden **Huge APP (3MB No OTA/1MB SPIFFS)** seçeneğini seç. Seçmezsen "Sketch too big" hatası alabilirsin.

Buton durumu her değiştiğinde (basınca 1, bırakınca 0) iot.pinoo.io'ya gönderilir. Gönderilen veri adı (data key) `butonStat`. Panoda bu adı kullanacağız.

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

Pinoo_Button buton(DOOR2);   // Buton Kapı 2'de

int oncekiDurum = -1;  // butonun son gönderilen durumu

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
  buton.begin();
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

  // Butonun durumu değişince hemen gönder
  int butonStat = buton.isPressed() ? 1 : 0;  // 1 = basılı, 0 = basılı değil
  if (butonStat != oncekiDurum) {
    oncekiDurum = butonStat;
    Serial.print("Buton: ");
    Serial.println(butonStat);
    tb.sendTelemetryData("butonStat", butonStat);
  }
  delay(20);
}
```

Seri Port Ekranı'nı **115200** baud hızında açarsan bağlantı adımlarını ve ölçülen değerleri görebilirsin.

**3. Adım: Değeri Panoda Gösterme**

Seri Port Ekranı'nı **115200** baud hızında açarsan bağlantı adımlarını ve ölçülen değerleri görebilirsin.

**3. Adım: Değeri Panoda Gösterme**

“Edit Mode” düğmesine ve ardından ”Add widget” düğmesine basalım. Cards kısmından “Simple value and chart card” nesnesini seçelim.

![](../assets/image-35.png){ width="224" loading=lazy }

![](../assets/image-37.png){ width="226" loading=lazy }

![](../assets/image-40.png){ loading=lazy }

Ayarları yapalım. Ardından “Ekle” düğmesine basalım.

Kaydet’e bastığımızda değerleri canlı olarak görüyorsanız işlem tamamdır.


---
icon: material/puzzle
---

# Karma Proje Yapalım!

Bu modülleri kullanarak, daha önce edindiğimiz bilgileri karma bir projede birleştirip uyguladık. LED, LDR, Röle ve Tilt Sensör modüllerini entegre ederek, sensör verilerine dayalı otomatik bir kontrol sistemi geliştirdik. Bu proje sayesinde modüllerin birlikte nasıl çalıştığını ve birbirleriyle nasıl etkileşime girdiğini daha iyi anladık. Bu tür uygulamalar, gerçek dünya senaryolarında pratik çözümler sağlamamıza yardımcı oldu.

#### Kullanılan Modüller ve İşlevleri

* **LED:** Işıklı göstergeler için kullanılır ve genellikle durum bildirmek amaçlı yanar veya söner.
* **LDR:** Işık şiddetini ölçen bir sensördür. Ortamın aydınlık veya karanlık olduğunu algılayarak diğer modüllere sinyal gönderir.
* **Röle:** Büyük akımları kontrol etmek için kullanılan bir anahtar gibi çalışır ve sistemdeki cihazların açılıp kapanmasını sağlar.
* **Tilt Sensör:** Eğilme veya hareketi algılayan bir sensördür. Cisimlerin hareketini veya konum değişikliklerini tespit eder.

Bu modüllerin bir araya gelerek oluşturduğu sistem, evdeki çeşitli cihazların ve ışıkların kontrolünü kolaylaştırır, enerji tasarrufu sağlar ve yaşam alanını daha güvenli hale getirir.

Öncelikle kartımıza LED (1. kapı), LDR (5. kapı), Röle (3. kapı), Tilt Sensör (2. kapı) modüllerini belirtilen kapılara bağlayalım.

iot.pinoo.io üzerinde bir gösterge paneli oluşturalım.

![](../assets/image-72.png){ loading=lazy }

Gösterge panelimiz resimdeki gibi olacak.

Sırasıyla,

Buttons sekmesinden 2 adet Power button,

Cards sekmesinden "Value and chart card" ve "Simple value and chart card" ekleyelim.

Ayarlarımız şu şekilde olmalı:

Led butonu için,

![](../assets/image-62.png){ loading=lazy }

Röle butonu için,

![](../assets/image-64.png){ loading=lazy }

Işık şiddeti kartı için,

![](../assets/image-65.png){ loading=lazy }

Hareket Var Mı? kartı için,

![](../assets/image-66.png){ loading=lazy }

ayarlarımızı yapalım.

Aşağıdaki kodu Arduino IDE programına yapıştıralım ve cihaz erişim anahtarı ile Wi-Fi bilgilerini dolduralım.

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

// Modüller
Pinoo_Led  led(DOOR1);          // LED Kapı 1'de
Pinoo_Tilt egimSensoru(DOOR2);  // Eğim (tilt) sensörü Kapı 2'de
Pinoo_Led  role(DOOR3);         // Röle Kapı 3'te (röle de LED gibi açılıp kapanır)
Pinoo_Ldr  isikSensoru(DOOR5);  // Işık sensörü Kapı 5'te

WiFiClient wifiIstemcisi;
Arduino_MQTT_Client mqttIstemcisi(wifiIstemcisi);
ThingsBoard tb(mqttIstemcisi);

bool oncekiHareket = false;
unsigned long sonIsikGonderimi = 0;

// Panodaki "Röle" düğmesi bu fonksiyonu çağırır
RPC_Response roleKontrol(const RPC_Data &veri) {
  bool ac = veri.as<bool>();
  if (ac) role.turnOn(); else role.turnOff();
  Serial.println(ac ? "Röle açıldı" : "Röle kapandı");
  return RPC_Response("status", ac);
}

// Panodaki "LED" düğmesi bu fonksiyonu çağırır
RPC_Response ledKontrol(const RPC_Data &veri) {
  bool ac = veri.as<bool>();
  if (ac) led.turnOn(); else led.turnOff();
  Serial.println(ac ? "LED yandı" : "LED söndü");
  return RPC_Response("ledStatus", ac);
}

const std::array<RPC_Callback, 2U> komutlar = {
  RPC_Callback{ "roleKontrol", roleKontrol },
  RPC_Callback{ "ledKontrol", ledKontrol }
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
  led.begin();
  egimSensoru.begin();
  role.begin();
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

  // Hareket durumu değişince hemen gönder
  bool hareket = egimSensoru.isTilted();
  if (hareket != oncekiHareket) {
    oncekiHareket = hareket;
    tb.sendTelemetryData("hareketVar", hareket);
    Serial.println(hareket ? "Hareket var" : "Hareket yok");
  }

  // Işık şiddetini 2 saniyede bir gönder
  if (millis() - sonIsikGonderimi >= 2000) {
    sonIsikGonderimi = millis();
    int isikSiddeti = isikSensoru.readValue();  // 0-1023 arası ham değer
    tb.sendTelemetryData("isikSiddeti", isikSiddeti);
    Serial.print("Işık şiddeti: ");
    Serial.println(isikSiddeti);
  }

  delay(50);
}
```

Kodu yükleyelim.

Kodu yükledikten sonra ev otomasyonunu test edebilir;

- :material-arrow-right-circle: [Pinoo'dan Telefona Mesaj Gönderelim!](phone-notifications.md)

dokümanındaki adımları takip ederek hareket algılandığında telefonunuza bildirim gönderebilir,

- :material-arrow-right-circle: ['Hey Google, Lambayı Aç' Diyelim! Google Asistan ile Pinoo'yu Kontrol Etmek](google-assistant.md)

dokümanındaki adımları takip ederek Pinoo kartınızı Google Asistan ile kontrol edebilirsiniz.


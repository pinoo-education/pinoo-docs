---
icon: material/robot
---

# Sıcaklığa Göre Işık Yansın! Otomasyon nedir? Nasıl Yapılır?

Düşün ki yazın sıcak bir günündesin. Odanın içi gittikçe ısınıyor. Pencereyi açmayı ya da klimayı çalıştırmayı unutmuşsun. Ama odadaki küçük bir sistem, ortamın sıcaklığını ölçüyor ve buna göre hareket ediyor. Sıcaklık 30 dereceyi geçtiğinde ışıkları kapatıyor, serinlemene yardımcı oluyor. Sıcaklık düştüğünde ise ışıkları yeniden açıyor. Sen hiçbir şey yapmadan odandaki sistem senin yerine düşünüp çalışıyor. İşte bu **otomasyon**!

### Otomasyon Nedir?

Otomasyon; bir işi insanların sürekli kontrol etmesine gerek kalmadan, belirli koşullar sağlandığında kendiliğinden gerçekleştiren sistemdir.

* İnsan müdahalesi gerekmez.
* Daha hızlı, verimli ve hatasız işler yapılır.
* Enerji tasarrufu sağlar.
* Hem zaman kazandırır hem de işleri kolaylaştırır.

Biz de bu yazıda, **Pinoo ESP32 kartı** ve **sıcaklık-nem sensörü** kullanarak bir **otomasyon sistemi** kuracağız. Hedefimiz: **Oda sıcaklığı 30 derecenin üzerindeyse ışık sönsün, 30 derecenin altındaysa ışık yansın.**

***

### Bize Gerekenler

* **Pinoo ESP32 Kartı**
* **Sıcaklık-Nem Sensör Modülü (DHT11)**
* **LED Modülü**

Bağlantılar:

* **Kapı 1**: sıcaklık-nem sensörü
* **Kapı 2**: LED modülü

***

### Kartımıza Kod Yükleme

Aşağıdaki kodu Arduino IDE'ye yapıştıralım. En üstteki üç satıra Wi-Fi adını, Wi-Fi şifreni ve iot.pinoo.io'daki cihazının **TOKEN**'ını yazalım. Kod Pinoo SDK'yı kullanır, ayrıca kütüphane kurmana gerek yok.

Kart sıcaklığı (`temperature`) ve nemi (`humidity`) 5 saniyede bir gönderir. Otomasyon zinciri sıcaklığa bakıp karta `setLight` komutunu yollar; kart da LED'i yakar ya da söndürür.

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
Pinoo_TempHumidity dht(DOOR1);  // Sıcaklık-nem sensörü Kapı 1'de
Pinoo_Led led(DOOR2);           // LED Kapı 2'de

WiFiClient wifiIstemcisi;
Arduino_MQTT_Client mqttIstemcisi(wifiIstemcisi);
ThingsBoard tb(mqttIstemcisi);

bool isikAcik = false;
unsigned long sonOlcum = 0;

// Kural zinciri (otomasyon) sıcaklığa göre bu komutu gönderir:
// setLight(true) -> LED yanar, setLight(false) -> LED söner
RPC_Response setLight(const RPC_Data &veri) {
  isikAcik = veri.as<bool>();
  if (isikAcik) led.turnOn(); else led.turnOff();
  Serial.println(isikAcik ? "Otomasyon: LED yandı" : "Otomasyon: LED söndü");
  tb.sendAttributeData("light", isikAcik);  // LED'in durumunu platforma bildir
  return RPC_Response("light", isikAcik);
}

const std::array<RPC_Callback, 1U> komutlar = {
  RPC_Callback{ "setLight", setLight }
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
  tb.RPC_Subscribe(komutlar.cbegin(), komutlar.cend());  // otomasyondan gelen komutları dinle
  tb.sendAttributeData("light", isikAcik);
  Serial.println("iot.pinoo.io'ya bağlandı!");
  return true;
}

void setup() {
  Serial.begin(115200);
  dht.begin();
  led.begin();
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

  // 5 saniyede bir sıcaklık ve nemi gönder
  if (millis() - sonOlcum >= 5000) {
    sonOlcum = millis();
    if (dht.read()) {
      float sicaklik = dht.getTemperature();
      float nem = dht.getHumidity();
      tb.sendTelemetryData("temperature", sicaklik);
      tb.sendTelemetryData("humidity", nem);
      Serial.print("Sıcaklık: ");
      Serial.print(sicaklik);
      Serial.print(" °C   Nem: %");
      Serial.println(nem);
    } else {
      Serial.println("Sensör okunamadı, kabloyu kontrol et.");
    }
  }

  delay(20);
}
```

### iot.pinoo.io Üzerinde Otomasyon Zinciri Kurma

1. iot.pinoo.io'da **Rule Chains** (Kural Zincirleri) sekmesine girin.
2. Sağ üstteki **+** düğmesinden **Import rule chain** seçeneğini açın.

    ![](../assets/image.png){ loading=lazy }

3. Kural zinciri dosyasını [bu bağlantıdan](https://drive.google.com/file/d/1OKPF8rEis2X1jbxAbGlE8KG50An15FdP/view?usp=sharing) indirin.
4. İndirdiğiniz dosyayı açılan pencereye sürükleyip bırakın ve **Import**'a basın.

    ![](../assets/image-1.png){ width="461" loading=lazy }

5. Otomasyon zinciriniz ekranda görünecek. İsterseniz kendinize göre düzenleyebilirsiniz (örneğin 30 derece sınırını değiştirmek gibi).
6. Sağ alttaki tik işaretine basarak kaydedin.

Son olarak, **Root Rule Chain** üzerinden otomasyon zincirinizi bağlayın ve tekrar kaydedin.

***

### Sonuç

Artık sistemimiz hazır! 🎉

* Oda sıcaklığı **30 derecenin üzerine çıkarsa LED sönecek.**
* Oda sıcaklığı **30 derecenin altına düşerse LED yanacak.**

Sen hiçbir şey yapmasan bile ışık, ortamın sıcaklığına göre kendi kendine çalışacak. İşte gerçek otomasyon tam da budur!


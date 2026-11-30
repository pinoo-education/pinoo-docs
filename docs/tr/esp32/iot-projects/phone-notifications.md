---
icon: material/message-text
---

# Telefona Bildirim Gönderelim

## Pinoo ile Telefona Bildirim Gönderme Projesi

> **“Sensör sallanır → Pinoo algılar → Telefonuna bildirim gelir”**

***

### Projenin Amacı

Bu projede:

✅ Pinoo ESP32 kartına bir **tilt sensörü** (sallanma sensörü) bağlayacağız<br>
✅ Bu sensör bir **hareket algıladığında**,<br>
✅ Kartımız bu bilgiyi **iot.pinoo.io** platformuna gönderecek<br>
✅ iot.pinoo.io üzerinden de **IFTTT kullanarak telefonumuza bir bildirim göndereceğiz**

***

### Gerekli Malzemeler

* 1 adet **Pinoo ESP32** kartı
* 1 adet **Tilt sensörü** (hareketle çalışan sensör)
* Bağlantı kabloları
* Arduino IDE yüklü bilgisayar
* Aktif Wi-Fi bağlantısı
* Telefon ve IFTTT Pro hesabı (telefonda IFTTT uygulaması kurulu)

***

### 1. Tilt Sensörü Nereye Bağlanır?

Tilt sensörü, sarsıntıyı/hareketi algılar.<br>
Bu projede sensör **Kapı 1**'e bağlanacak.

#### Bağlantı Şeması:

![](../assets/sema-4.png){ width="375" loading=lazy }

***

### 2. Arduino Kodunu Yükleyelim

Aşağıdaki kod, Pinoo kartının:

* Wi-Fi’ye bağlanmasını sağlar
* Tilt sensöründen gelen sinyali okur
* Hareket algılandığında bunu **iot.pinoo.io** üzerinden gönderir

**Not:** Kodun en üstündeki üç satıra Wi-Fi adını, Wi-Fi şifresini ve iot.pinoo.io'daki cihazının **TOKEN**'ını yazın. Kod Pinoo SDK'yı kullanır.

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

Pinoo_Tilt egimSensoru(DOOR1);  // Eğim (tilt) sensörü Kapı 1'de

WiFiClient wifiIstemcisi;
Arduino_MQTT_Client mqttIstemcisi(wifiIstemcisi);
ThingsBoard tb(mqttIstemcisi);

bool oncekiHareket = false;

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
  egimSensoru.begin();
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
    Serial.print("Hareket durumu gönderildi: ");
    Serial.println(hareket ? "Var" : "Yok");
  }

  delay(50);
}
```

***

### 3. IFTTT'de Bildirim Kuralı Oluşturma

1. [ifttt.com](https://ifttt.com)'a girin ve oturum açın. Telefonunuza da **IFTTT** uygulamasını kurup aynı hesapla giriş yapın.
2. **Create** düğmesine basın.

#### If This: Webhooks

1. **If This**'e tıklayın, arama kutusuna **Webhooks** yazıp seçin.
2. **Receive a web request** seçeneğini seçin.
3. **Event Name** kutusuna `hareketVar` yazın ve **Create trigger**'a basın.

#### Then That: Bildirim

1. **Then That**'e tıklayın, arama kutusuna **Notifications** yazıp seçin.
2. **Send a notification from the IFTTT app** seçeneğini seçin.
3. Mesaj kutusuna şunu yazın: `Pinoo hareket algıladı!`
4. **Create action** → **Continue** → **Finish** deyin.

!!! warning "Webhooks için IFTTT Pro gerekir"
    IFTTT, Webhooks servisini yalnız Pro üyelikte açıyor. Bu yüzden bu projede bir IFTTT Pro hesabı gerekir.

!!! note "SMS ne olacak?"
    IFTTT'nin SMS servisi yalnız ABD ve Kanada'daki numaralarda çalışır. Türkiye'de bildirim, e-posta (**Email**) ya da **Telegram** servisini kullanın.

#### IFTTT anahtarınızı alın

1. [ifttt.com/maker_webhooks](https://ifttt.com/maker_webhooks) sayfasını açın ve sağ üstteki **Documentation**'a tıklayın.
2. Sayfanın başında **Your key is:** yazan yerdeki anahtarı kopyalayın. Bir sonraki adımda bu anahtarı kullanacağız.

***

### 4. iot.pinoo.io'dan IFTTT'ye Haber Verme

Kart, hareket olduğunda iot.pinoo.io'ya `hareketVar: true` verisini gönderir. Şimdi iot.pinoo.io'ya şunu öğreteceğiz: "Bu veri gelince IFTTT'yi çağır."

1. iot.pinoo.io'da **Rule Chains** (Kural Zincirleri) sekmesine girip **Root Rule Chain**'i açın.
2. Soldaki listeden bir **script** (filter) düğümünü ekrana sürükleyin. Adını `Hareket var mı?` koyun ve içine şunu yazın:

    ```javascript
    return msg.hareketVar == true;
    ```

3. **Message Type Switch** düğümünden bu yeni düğüme bir ok çekin ve bağlantı türü olarak **Post telemetry**'yi seçin.
4. Soldaki listeden bir **rest api call** (external) düğümünü sürükleyin ve şöyle doldurun:
    * **Endpoint URL pattern**: `https://maker.ifttt.com/trigger/hareketVar/with/key/IFTTT_ANAHTARINIZ`
    * **Request method**: `POST`
5. `Hareket var mı?` düğümünden bu düğüme bir ok çekin ve bağlantı türü olarak **True**'yu seçin.
6. Sağ alttaki tik işaretine basarak zinciri kaydedin.

Artık kart her hareket algıladığında iot.pinoo.io, IFTTT'deki `hareketVar` olayını tetikler. IFTTT de telefonunuza bildirimi gönderir.

***

### 5. Test Edelim

1. Kodu kartınıza yükleyin.
2. Tilt sensörünü hafifçe sallayın ya da eğin.
3. Seri Port Ekranı'nda `Hareket durumu gönderildi: Var` yazısını görün.
4. Birkaç saniye içinde telefonunuza **Pinoo hareket algıladı!** bildirimi gelir. 📩

***

### Güvenlik ve İpuçları

* Tilt sensörünü düzgün bağladığınızdan emin olun (GND yanlış bağlanırsa çalışmaz)
* Bildirim gelmiyorsa telefonda IFTTT uygulamasının bildirim izni açık mı, kontrol edin
* IFTTT'de applet'in **Activity** kısmından tetiklenip tetiklenmediğini görebilirsiniz
* IFTTT anahtarınızı kimseyle paylaşmayın


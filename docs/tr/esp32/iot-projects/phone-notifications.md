---
icon: material/message-text
---

# SMS Göndermek

## Pinoo ile SMS Gönderme Projesi

> **“Sensör sallanır → Pinoo algılar → Telefonuna SMS gelir”**

***

### Projenin Amacı

Bu projede:

✅ Pinoo ESP32 kartına bir **tilt sensörü** (sallanma sensörü) bağlayacağız<br>
✅ Bu sensör bir **hareket algıladığında**,<br>
✅ Kartımız bu bilgiyi **iot.pinoo.io** platformuna gönderecek<br>
✅ iot.pinoo.io üzerinden de **IFTTT kullanarak telefonumuza bir SMS göndereceğiz**

***

### Gerekli Malzemeler

* 1 adet **Pinoo ESP32** kartı
* 1 adet **Tilt sensörü** (hareketle çalışan sensör)
* Bağlantı kabloları
* Arduino IDE yüklü bilgisayar
* Aktif Wi-Fi bağlantısı
* Telefon ve IFTTT hesabı

***

Videomuzu izleyerek kurulum adımlarını anlayabilirsiniz.

<div class="pinoo-video"><iframe src="https://www.youtube-nocookie.com/embed/-l19hty9aqI" title="Video" loading="lazy" allowfullscreen></iframe></div>

### 1. Tilt Sensörü Nereye Bağlanır?

Tilt sensörü, sarsıntıyı/hareketi algılar.<br>
Bu projede sensör 1. kapıya bağlanacak.

#### Bağlantı Şeması:
![](../assets/sema-4.png){ width="375" loading=lazy }
***

### 2. Arduino Kodunu Yükleyelim

Aşağıdaki kod, Pinoo kartının:

* Wi-Fi’ye bağlanmasını sağlar
* Tilt sensöründen gelen sinyali okur
* Hareket algılandığında bunu **iot.pinoo.io** üzerinden gönderir

**Not:** Kodda `WIFI_SSID`, `WIFI_PASSWORD`, `TOKEN` bilgilerini kendi ağınıza göre doldurun.

```cpp
#include <WiFi.h>
#include <Arduino_MQTT_Client.h>
#include <ThingsBoard.h>

// Wi-Fi ve ThingsBoard ayarları
constexpr char WIFI_SSID[] = "Wi-Fi";
constexpr char WIFI_PASSWORD[] = "PASS";
constexpr char TOKEN[] = "token";
constexpr char THINGSBOARD_SERVER[] = "iot.pinoo.io";
constexpr uint16_t THINGSBOARD_PORT = 1883U;
constexpr uint32_t MAX_MESSAGE_SIZE = 2048U;
constexpr uint32_t SERIAL_DEBUG_BAUD = 115200U;

// Donanım pinleri
#define LED_PIN 16
#define MOTION_PIN 17
#define ROLE_PIN 18
#define LDR_PIN 36

// Bağlantılar
WiFiClient wifiClient;
Arduino_MQTT_Client mqttClient(wifiClient);
ThingsBoardSized<32> tb(mqttClient, MAX_MESSAGE_SIZE);

// Fonksiyon prototipleri
void initWiFi();
bool reconnect();
RPC_Response roleKontrol(const RPC_Data &data);
RPC_Response ledKontrol(const RPC_Data &data);
void sendMotionToThingsBoard(bool hareketVar);
void sendLDRToThingsBoard();

// RPC tanımları
const std::array<RPC_Callback, 12U> callbacks = {
  RPC_Callback{ "roleKontrol", roleKontrol },
  RPC_Callback{ "ledKontrol", ledKontrol }
};

// Hareket değişimini izlemek için değişken
bool previousMotionState = false;
unsigned long lastLdrSentTime = 0;

void setup() {
  Serial.begin(SERIAL_DEBUG_BAUD);
  pinMode(ROLE_PIN, OUTPUT);
  pinMode(MOTION_PIN, INPUT);
  pinMode(LED_PIN, OUTPUT);
  pinMode(LDR_PIN, INPUT);

  analogReadResolution(10);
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

  // Hareket algılama
  bool currentMotionState = digitalRead(MOTION_PIN);
  if (currentMotionState != previousMotionState) {
    previousMotionState = currentMotionState;
    sendMotionToThingsBoard(currentMotionState);
  }

  // Her 2 saniyede bir LDR verisi gönder
  if (millis() - lastLdrSentTime > 2000) {
    lastLdrSentTime = millis();
    sendLDRToThingsBoard();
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

// Hareket durumunu ThingsBoard'a gönder
void sendMotionToThingsBoard(bool hareketVar) {
  String jsonData = "{\"hareketVar\":";
  jsonData += hareketVar ? "true" : "false";
  jsonData += "}";

  tb.sendTelemetryJson(jsonData.c_str());
  Serial.print("Hareket durumu gönderildi: ");
  Serial.println(hareketVar ? "Var" : "Yok");
}

// LDR değerini ThingsBoard'a gönder
void sendLDRToThingsBoard() {
  int ldrDegeri = analogRead(LDR_PIN);
  String jsonData = "{\"isikSiddeti\":" + String(ldrDegeri) + "}";
  tb.sendTelemetryJson(jsonData.c_str());
  Serial.print("LDR değeri gönderildi: ");
  Serial.println(ldrDegeri);
}

// roleKontrol RPC metodu
RPC_Response roleKontrol(const RPC_Data &data) {
  int dataInt = data;
  digitalWrite(ROLE_PIN, dataInt == 1 ? HIGH : LOW);
  return RPC_Response("status", dataInt);
}

// ledKontrol RPC metodu
RPC_Response ledKontrol(const RPC_Data &data) {
  int dataInt = data;
  digitalWrite(LED_PIN, dataInt == 1 ? HIGH : LOW);
  return RPC_Response("ledStatus", dataInt);
}

```

***

### 3. IFTTT ile SMS Otomasyonu Oluşturma

#### 1. [https://ifttt.com](https://ifttt.com)'a gidin ve oturum açın

#### 2. “Create” butonuna basın

***

#### IF THIS: Webhooks

1. “**If This**” butonuna tıklayın
2. Arama kutusuna **“Webhooks”** yazın
3. “**Receive a web request**” seçeneğini seçin
4. **Event Name** olarak: `hareketVar` yazın
5. “Create Trigger” butonuna basın

***

#### THEN THAT: SMS

1. “Then That” adımında **SMS** yazıp **SMS hizmetini seçin**
2. **“Send me an SMS”** seçeneğini seç
3.  Mesaj içeriğine şunu yazın:

    ```
    Pinoo hareket algıladı!
    ```
4. “Create Action” → “Continue” → “Finish” deyin.

> İlk SMS otomasyonun hazır!

**Not:** SMS hizmeti yalnızca bazı bölgelerde çalışır. Türkiye'de IFTTT SMS bazen desteklenmeyebilir. Eğer SMS çalışmazsa **Telegram, Email veya WhatsApp entegrasyonu** alternatif olarak kullanılabilir.

***

### 4. iot.pinoo.io ile Webhook Bağlantısını Kurma

Tilt sensörü hareketi algıladığında, Arduino kodu şu JSON verisini gönderiyor:

```json
{
  "hareketVar": true
}
```

Bu sayede iot.pinoo.io, “hareketVar” adında bir olay oluştuğunu IFTTT’ye bildiriyor.<br>
IFTTT bu olayı yakalayıp → SMS tetikliyor.

***

### 5. Test Edelim

1. Arduino kodunu kartınıza yükleyin
2. Tilt sensörünü hafifçe sallayın veya eğin
3. Serial monitörde “Hareket durumu gönderildi: Var” yazısını görün
4. Eğer her şey doğruysa **telefonunuza SMS geldiğini göreceksiniz** 📩

***

### Güvenlik ve İpuçları

* Tilt sensörünü düzgün bağladığınızdan emin olun (GND yanlış bağlanırsa çalışmaz)
* SMS çalışmıyorsa e-posta bildirimi veya Google Asistan ile entegrasyon deneyin
* IFTTT’de “activity” kısmından tetiklenip tetiklenmediğini kontrol edebilirsiniz

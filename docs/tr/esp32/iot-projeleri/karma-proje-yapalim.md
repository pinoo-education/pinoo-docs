# Karma Proje Yapalım!

Bu modülleri kullanarak, daha önce edindiğimiz bilgileri karma bir projede birleştirip uyguladık. LED, LDR, Röle ve Tilt Sensör modüllerini entegre ederek, sensör verilerine dayalı otomatik bir kontrol sistemi geliştirdik. Bu proje sayesinde modüllerin birlikte nasıl çalıştığını ve birbirleriyle nasıl etkileşime girdiğini daha iyi anladık. Bu tür uygulamalar, gerçek dünya senaryolarında pratik çözümler sağlamamıza yardımcı oldu.

#### Kullanılan Modüller ve İşlevleri

* **LED:** Işıklı göstergeler için kullanılır ve genellikle durum bildirmek amaçlı yanar veya söner.
* **LDR:** Işık şiddetini ölçen bir sensördür. Ortamın aydınlık veya karanlık olduğunu algılayarak diğer modüllere sinyal gönderir.
* **Röle:** Büyük akımları kontrol etmek için kullanılan bir anahtar gibi çalışır ve sistemdeki cihazların açılıp kapanmasını sağlar.
* **Tilt Sensör:** Eğilme veya hareketi algılayan bir sensördür. Cisimlerin hareketini veya konum değişikliklerini tespit eder.

Bu modüllerin bir araya gelerek oluşturduğu sistem, evdeki çeşitli cihazların ve ışıkların kontrolünü kolaylaştırır, enerji tasarrufu sağlar ve yaşam alanını daha güvenli hale getirir.

Öncelikle kartımıza LED (1. kapı), LDR (5. kapı), Röle (3. kapı), Tilt Sensör (2. kapı) mödüllerini belirtilen kapılara bağlayalım.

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

Kodu yükleyelim.

Kodu yükledikten sonra ev otomasyonunu test edebilir;

- :material-arrow-right-circle: [Pinoo'dan Telefona Mesaj Gönderelim!](pinoodan-telefona-mesaj-gonderelim.md)

dökümanındaki adımları takip ederek hareket algılanması durumunda SMS gönderebilir,

- :material-arrow-right-circle: ['Hey Google, Lambayı Aç' Diyelim! Google Asistan ile Pinoo'yu Kontrol Etmek](hey-google-lambayi-ac-diyelim-google-asistan-ile-pinooyu-kontrol-etmek.md)

dökümanındaki adımları takip ederek Pinoo kartınızı Google Asistan ile kontrol edebilirsiniz.

---
icon: material/flower
---

# Pinoo ile Bitkimizi Yönetelim!

Bu döküman, bir bitkiyi Pinoo kartı ve çeşitli sensörler kullanarak nasıl kontrol edeceğinizi anlatmaktadır. Hedefimiz, IoT platformu aracılığıyla bitki bakımını ve izlemeyi kolaylaştırmaktır.

#### Kullanılan Modüllerin İşlevleri

* **LDR (5. kapı):** Işık seviyesini ölçmek için kullanılır. Bitkinin ihtiyaç duyduğu ışığı sağlayıp sağlamadığını kontrol edebiliriz.
* **Röle (3. kapı):** Elektrik devresini açıp kapatmaya yarar. Otomatik sulama sistemlerinde su pompasını kontrol etmek için kullanılabilir.
* **DHT11 Sıcaklık Nem Sensörü (2. kapı):** Ortam sıcaklığı ve nemini ölçer. Bu sayede bitkinin ideal büyüme koşullarını sağlamak için gerekli ayarlamaları yapabilirsiniz.

Yukarıdaki modülleri kullanarak bitkinin temel gereksinimlerini izleyip kontrol edebilirsiniz.

iot.pinoo.io'da aşağıdaki gibi bir gösterge paneli oluşturalım.

![](../assets/image-67.png){ loading=lazy }

Sırasıyla,

Buttons sekmesinden 1 adet Power button,

Cards sekmesinden 3 adet "Simple value and chart card" ekleyelim.

Sıcaklık kartı için,

![](../assets/image-68.png){ loading=lazy }

Nem kartı için,

![](../assets/image-69.png){ loading=lazy }

Işık şiddeti kartı için,

![](../assets/image-70.png){ loading=lazy }

Röle kartı için,

![](../assets/image-71.png){ loading=lazy }

ayarları yapalım.

Ardından aşağıdaki kodu Arduino IDE programına yapıştıralım ve cihaz erişim anahtarı ile Wi-Fi bilgilerini dolduralım.

```cpp
#include <WiFi.h>
#include <Arduino_MQTT_Client.h>
#include <ThingsBoard.h>
#include <DHT11.h>

// Wi-Fi ve ThingsBoard ayarları
constexpr char WIFI_SSID[] = "Wi-Fi";
constexpr char WIFI_PASSWORD[] = "PASS";
constexpr char TOKEN[] = "token";
constexpr char THINGSBOARD_SERVER[] = "iot.pinoo.io";
constexpr uint16_t THINGSBOARD_PORT = 1883U;
constexpr uint32_t MAX_MESSAGE_SIZE = 2048U;
constexpr uint32_t SERIAL_DEBUG_BAUD = 115200U;

// Donanım pinleri
#define ROLE_PIN 18
#define LDR_PIN 36
#define DHT_PIN 17

// Bağlantılar
WiFiClient wifiClient;
Arduino_MQTT_Client mqttClient(wifiClient);
ThingsBoardSized<32> tb(mqttClient, MAX_MESSAGE_SIZE);
DHT11 dht(DHT_PIN);

// Fonksiyon prototipleri
void initWiFi();
bool reconnect();
RPC_Response roleKontrol(const RPC_Data &data);
void sendSensorDataToThingsBoard();

// RPC tanımları
const std::array<RPC_Callback, 12U> callbacks = {
  RPC_Callback{ "roleKontrol", roleKontrol }
};

// Zaman kontrolü
unsigned long lastSensorSentTime = 0;

void setup() {
  Serial.begin(SERIAL_DEBUG_BAUD);
  pinMode(ROLE_PIN, OUTPUT);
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

  // Her 500 milisaniyede bir sensör verilerini gönder
  if (millis() - lastSensorSentTime > 500) {
    lastSensorSentTime = millis();
    sendSensorDataToThingsBoard();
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

// Sensör verilerini ThingsBoard'a gönder
void sendSensorDataToThingsBoard() {
  int ldrDegeri = analogRead(LDR_PIN);
  int sicaklik = dht.readTemperature();
  int nem = dht.readHumidity();

  String jsonData = "{\"isikSiddeti\":";
  jsonData += ldrDegeri;
  jsonData += ",\"sicaklik\":";
  jsonData += sicaklik;
  jsonData += ",\"nem\":";
  jsonData += nem;
  jsonData += "}";

  tb.sendTelemetryJson(jsonData.c_str());

  Serial.println("Veriler gönderildi:");
  Serial.println(jsonData);
}

```

Kodumuzu yükleyelim.

Kodunuz yüklendiğinde grafiklerden sıcaklık, nem ve ışık şiddeti verilerini okuyabilecek, butonu kullanarak röleyi çalıştırabileceksiniz.


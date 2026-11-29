---
icon: material/cloud-upload
---

# Sıcaklık ve Nemi iot.pinoo.io'da Gösterelim

Bu dökümanda Pinoo kartımıza bağlı olan sıcaklık ve nem sensöründen gelen veriyi iot.pinoo.io üzerinde göstereceğiz.

&#x20;

## Sıcaklık ve Nem Sensörü Nedir?

Sıcaklık ve nem sensörleri, ortamın sıcaklık ve nem seviyelerini ölçen elektronik cihazlardır. Bu sensörler, genellikle dijital veya analog sinyaller üreterek cihazlara veri aktarır ve çevresel koşulların izlenmesini sağlar. Birçok uygulamada, özellikle iklim izleme, hava durumu istasyonu, sera otomasyonu gibi alanlarda yaygın olarak kullanılır.

&#x20;

**1.  Adım: Sensör için Gerekli Ortamı Hazırlama**

Sıcaklık ve nem sensörü modülünü Pinoo kartımızdaki mor gözüken kapılardan birine bağlayalım. Pin numarasını not edelim.

![](../assets/image-47.png){ loading=lazy }

Aşağıdaki kodu Arduino IDE üzerine yapıştıralım.

Koddaki Wi-Fi kısımlarını ve TOKEN bilgisini girelim.

```arduino
DHT11 dht11(16); // 1. kapı
Bu kısımda 16 yazan yer sizin sensörü bağlayacağınız pindir.
```

Kodu Arduino IDE ile yükleyin.

```arduino
#include <DHT11.h>
#include <WiFi.h> // ESP32 ile gelen WiFi kütüphanesi
#include <Arduino_MQTT_Client.h> // MQTT Bağlantı Kütüphanesi (ThingsBoard için)
#include <ThingsBoard.h> // ThingsBoard Kütüphanesi

// Wi-Fi ve ThingsBoard ayarlamaları
constexpr char WIFI_SSID[] = "Wi-Fi Adınız"; // Wifi Adı
constexpr char WIFI_PASSWORD[] = "Wi-Fi Şifreniz"; // Wifi Şifresi
constexpr char TOKEN[] = "Token"; // ThingsBoard erişim anahtarı
constexpr char THINGSBOARD_SERVER[] = "iot.pinoo.io"; // ThingsBoard sunucusu

// Gerekli kısımlar
constexpr uint16_t THINGSBOARD_PORT = 1883U; // ThingsBoard sunucu portu
constexpr uint32_t MAX_MESSAGE_SIZE = 2048U; // Maksimum mesaj boyutu
constexpr uint32_t SERIAL_DEBUG_BAUD = 115200U; // Seri port hızı

// WiFi ve MQTT istemcilerinin ayarlanması
WiFiClient wifiClient;
Arduino_MQTT_Client mqttClient(wifiClient);
ThingsBoardSized<32> tb(mqttClient, MAX_MESSAGE_SIZE);

// Metod tanımlamaları
void initWiFi(); // WiFi başlatma metodu
bool reconnect(); // WiFi yeniden bağlanma kontrol metodu
void processTime(const JsonVariantConst &data); // Zaman işleme metodu
void sendDataToThingsBoard(float isikSiddeti); // Verileri ThingsBoard'a gönderme metodu
RPC_Response ledKontrol(const RPC_Data &data);

// RPC callback tanımlamaları
const std::array<RPC_Callback, 12U> callbacks = {
  RPC_Callback{ "ledKontrol", ledKontrol }
};

#define led 16
#define ldrPin 32 // LDR'yi bağladığınız pin
DHT11 dht11(16);

int ldrValue = 0;        // LDR'den okunan değer
int ldrPercentage = 0;
int sicaklik = 0;
int nem = 0;

void setup() {
  Serial.begin(SERIAL_DEBUG_BAUD); // Seri port başlatma
  pinMode(led, OUTPUT);

  analogReadResolution(10); // Analog okuma çözünürlüğü
  delay(1000); // 1 saniye bekle
  initWiFi(); // WiFi başlat

  // ThingsBoard bağlantısını başlat
  if (!tb.connect(THINGSBOARD_SERVER, TOKEN, THINGSBOARD_PORT)) {
    Serial.println("Failed to connect to ThingsBoard"); // ThingsBoard bağlantısı başarısız
    while (true)
      ;
  }

  // RPC geri aramaları için abone ol
  if (!tb.RPC_Subscribe(callbacks.cbegin(), callbacks.cend())) {
    Serial.println("Failed to subscribe for RPC"); // RPC abone olma başarısız
    while (true)
      ;
  }
}

// loop metodu
void loop() {
  if (!reconnect()) { // WiFi yeniden bağlanma kontrol
    return;
  }
  //isikSiddetiKontrol();
  sicaklik = dht11.readTemperature();
  nem = dht11.readHumidity();
  sendDataToThingsBoard(ldrValue, nem, sicaklik);
  tb.loop(); // ThingsBoard döngüsü
  delay(10);  // Küçük bir gecikme
}

void isikSiddetiKontrol() {
  ldrValue = analogRead(ldrPin);  // LDR'den veri oku
  ldrPercentage = map(ldrValue, 0, 1023, 0, 100);
  Serial.print("Işık Seviyesi: ");
  Serial.println(ldrValue);       // Işık seviye değerini seri monitöre yaz
}

// WiFi başlatma metodu
void initWiFi() {
  Serial.println("Connecting to WiFi...");
  WiFi.begin(WIFI_SSID, WIFI_PASSWORD);
  while (WiFi.status() != WL_CONNECTED) {
    delay(500);
    Serial.print(".");
  }
  Serial.println("WiFi connected");
}

// WiFi yeniden bağlanma kontrol metodu
bool reconnect() {
  if (WiFi.status() != WL_CONNECTED) {
    initWiFi();
  }
  return WiFi.status() == WL_CONNECTED;
}

// Verileri ThingsBoard'a gönderme metodu
void sendDataToThingsBoard(float isikSiddeti, int nem, int sicaklik) {
  String jsonData = "{\"isikSiddeti\":" + String(isikSiddeti) + ", \"nem\":"
                    + String(nem) + ", \"sicaklik\":" + String(sicaklik) + "}";
  tb.sendTelemetryJson(jsonData.c_str());
  Serial.println("Data sent to ThingsBoard");
}

// Sulama kontrol metodu
RPC_Response ledKontrol(const RPC_Data &data) {
  int dataInt = data;
  if (dataInt == 1) {
    digitalWrite(led, HIGH);
  }
  else{
    digitalWrite(led, LOW);
  }
  return RPC_Response("status", dataInt);  // Yeni durum ile yanıt ver
}

```

“Edit Mode” düğmesine ve ardından ”Add widget” düğmesine basalım. Cards kısmından “Simple value and chart card” nesnesini seçelim.

![](../assets/image-48.png){ loading=lazy }

![](../assets/image-50.png){ loading=lazy }

![](../assets/image-51.png){ loading=lazy }

Sıcaklık için bu ayarları yapalım.

![](../assets/image-52.png){ loading=lazy }

Nem için bu ayarları yapalım.

Kaydet’e bastığımızda değerleri canlı olarak görüyorsanız işlem tamamdır.


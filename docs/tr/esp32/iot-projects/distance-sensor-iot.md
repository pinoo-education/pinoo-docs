---
icon: material/cloud-upload
---

# Mesafeyi iot.pinoo.io'da Gösterelim

Bu dökümanda Pinoo kartımıza bağlı olan mesafe sensöründen gelen veriyi iot.pinoo.io üzerinde göstereceğiz.

## Ultrasonik Mesafe Sensörü Nedir?

Ultrasonik mesafe sensörleri, ses dalgaları kullanarak bir nesneye olan mesafeyi ölçen cihazlardır. Çalışma prensibi, ses dalgalarının bir nesneye gönderilmesi ve bu dalgaların nesneden yansıyarak geri dönmesini ölçme esasına dayanır. Geri dönen dalgaların süresi, mesafe hesaplamasında kullanılır. Bu sensörler; robotik uygulamalar, otomasyon sistemleri ve engel tespiti gibi alanlarda yaygın olarak kullanılır.

&#x20;

**1.  Adım: Sensör için Gerekli Ortamı Hazırlama**

Mesafe sensör modülünü Pinoo kartımızdaki yeşil-mor gözüken kapılardan birine bağlayalım. 3. veya 4. kapılardan birine bağlantı uygun olacaktır.
![](../assets/image-34.png){ loading=lazy }
Aşağıdaki kodu Arduino IDE üzerine yapıştıralım.

Koddaki Wi-Fi kısımlarını ve TOKEN bilgisini girelim.

```arduino
// 3. kapı için
#define trigPin 19
#define echoPin 18

// 4. kapı için
#define trigPin 23
#define echoPin 5
```

Kodu Arduino IDE ile yükleyin.

```arduino
// Some code

#include <WiFi.h> // ESP32 ile gelen WiFi kütüphanesi
#include <Arduino_MQTT_Client.h> // MQTT Bağlantı Kütüphanesi (ThingsBoard için)
#include <ThingsBoard.h> // ThingsBoard Kütüphanesi

// Wi-Fi ve ThingsBoard ayarlamaları
constexpr char WIFI_SSID[] = "Wi-Fi"; // Wifi Adı
constexpr char WIFI_PASSWORD[] = "Şifre"; // Wifi Şifresi
constexpr char TOKEN[] = "TOKEN"; // ThingsBoard erişim anahtarı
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
void sendDataToThingsBoard(int mesafe); // Verileri ThingsBoard'a gönderme metodu

// RPC callback tanımlamaları
const std::array<RPC_Callback, 12U> callbacks = {
  
};

#define trigPin 19
#define echoPin 18

long duration;
float distanceCm;
float distanceInch;

#define SOUND_SPEED 0.034
#define CM_TO_INCH 0.393701

void setup() {
  Serial.begin(SERIAL_DEBUG_BAUD); // Seri port başlatma
  pinMode(echoPin, INPUT);
  pinMode(trigPin, OUTPUT);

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
  // trigPin'i temizler
  digitalWrite(trigPin, LOW);
  delayMicroseconds(2);
  // TrigPin'i 10 mikro saniye boyunca YÜKSEK durumuna ayarlar
  digitalWrite(trigPin, HIGH);
  delayMicroseconds(10);
  digitalWrite(trigPin, LOW);

  // echoPin'i okur, ses dalgası seyahat süresini mikrosaniye cinsinden döndürür
  duration = pulseIn(echoPin, HIGH);

  // mesafeyi hesapla
  distanceCm = duration * SOUND_SPEED / 2;

  // İnçe dönüştür
  distanceInch = distanceCm * CM_TO_INCH;

  // Seri Monitörde mesafeyi yazdırır
  Serial.print("Distance (cm): ");
  Serial.println(distanceCm);
  Serial.print("Distance (inch): ");
  Serial.println(distanceInch);

  sendDataToThingsBoard(distanceCm);

  tb.loop(); // ThingsBoard döngüsü
  delay(10);  // Küçük bir gecikme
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
void sendDataToThingsBoard(int mesafe) {
  String jsonData = "{\"mesafe\":" + String(mesafe) + "}";
  tb.sendTelemetryJson(jsonData.c_str());
  Serial.println("Data sent to ThingsBoard");
}

```

“Edit Mode” düğmesine ve ardından ”Add widget” düğmesine basalım. Cards kısmından “Simple value and chart card” nesnesini seçelim.

![](../assets/image-35.png){ width="224" loading=lazy }

![](../assets/image-37.png){ width="226" loading=lazy }

Ayarları yapalım. Ardından “Ekle” düğmesine basalım.

![](../assets/image-38.png){ loading=lazy }

Kaydet’e bastığımızda değerleri canlı olarak görüyorsanız işlem tamamdır.


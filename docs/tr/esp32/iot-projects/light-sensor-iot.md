---
icon: material/cloud-upload
---

# Işık Seviyesini iot.pinoo.io'da Gösterelim

Bu dökümanda Pinoo kartımıza bağlı olan LDR ışık şiddeti sensöründen gelen veriyi iot.pinoo.io üzerinde göstereceğiz.&#x20;

&#x20;

## LDR Sensörü Nedir?

LDR (Light Dependent Resistor) sensörü, ışık şiddetine bağlı olarak direnci değişen bir elektronik bileşendir. Üzerine düşen ışık miktarı arttığında direnci azalır, azaldığında ise arttır. Bu özellik, LDR sensörlerini çevresel ışık seviyelerini algılamak için ideal hale getirir. LDR sensörleri, otomatik aydınlatma sistemleri, akıllı cihazlar ve çeşitli ölçüm uygulamalarında sıkça kullanılmaktadır.

**1.  Adım: Sensör için Gerekli Ortamı Hazırlama**

LDR modülünü Pinoo kartımızdaki kırmızı gözüken kapılardan birine bağlayalım. Pin numarasını not edelim.

![](../assets/image-53.png){ loading=lazy }

Aşağıdaki kodu Arduino IDE üzerine yapıştıralım.

Koddaki Wi-Fi kısımlarını ve TOKEN bilgisini girelim.

```arduino
#define ldrPin 32 // 8. kapı
```

kısmında Işık Sensörünü bağladığınız kapının pin numarasını yazın.

Kodu Arduino IDE ile yükleyin.

```arduino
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

int ldrValue = 0;        // LDR'den okunan değer
int ldrPercentage = 0;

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
  isikSiddetiKontrol();
  sendDataToThingsBoard(ldrValue);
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
void sendDataToThingsBoard(float isikSiddeti) {
  String jsonData = "{\"isikSiddeti\":" + String(isikSiddeti) + "}";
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

![](../assets/image-42.png){ width="224" loading=lazy }

![](../assets/image-43.png){ width="226" loading=lazy }

![](../assets/image-54.png){ loading=lazy }

Gelen ekranda oluşturduğunuz cihazı seçin ve “Data key” kısmını “isikSiddeti” olarak değiştirip ekleye basın. Dilerseniz özelleştirme yapabilirsiniz.

![](../assets/image-55.png){ loading=lazy }

Kaydet’e bastığımızda değerleri canlı olarak görüyorsanız işlem tamamdır.


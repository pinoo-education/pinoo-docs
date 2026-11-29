---
icon: material/cloud-upload
---

# Butonla iot.pinoo.io'ya Veri Gönderelim

Bu dökümanda Pinoo kartımıza bağlı olan butondan gelen veriyi iot.pinoo.io üzerinde göstereceğiz.

&#x20;

## **Buton Nedir?**

Buton, bir elektrik devresinde akımı başlatmak veya durdurmak için kullanılan basit bir anahtardır. Genellikle basıldığında iki temas noktası arasında elektrik bağlantısı kurarak devreyi tamamlar veya keser. Elektronik projelerde sıkça kullanılan butonlar, kullanıcının fiziksel bir hareketle devre üzerinde etkileşimde bulunmasını sağlar.

1\.   Adım: Buton için Gerekli Ortamı Hazırlama

Buton modülünü Pinoo kartımızdaki mor gözüken kapılardan birine bağlayalım. Pin numarasını not edelim.
![](../assets/image-39.png){ loading=lazy }
Aşağıdaki kodu Arduino IDE üzerine yapıştıralım.

Koddaki Wi-Fi kısımlarını ve TOKEN bilgisini girelim.

```arduino
#define buton 17 // (2. kapı)
```

Kodu Arduino IDE ile yükleyin.

```arduino
#include <WiFi.h> // ESP32 ile gelen WiFi kütüphanesi
#include <Arduino_MQTT_Client.h> // MQTT Bağlantı Kütüphanesi (ThingsBoard için)
#include <ThingsBoard.h> // ThingsBoard Kütüphanesi

// Wi-Fi ve ThingsBoard ayarlamaları
constexpr char WIFI_SSID[] = "Wi-Fi"; // Wifi Adı
constexpr char WIFI_PASSWORD[] = "Şifre"; // Wifi Şifresi
constexpr char TOKEN[] = "token"; // ThingsBoard erişim anahtarı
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
void sendDataToThingsBoard(int butonStat); // Verileri ThingsBoard'a gönderme metodu

// RPC callback tanımlamaları
const std::array<RPC_Callback, 12U> callbacks = {
  
};

#define buton 17

void setup() {
  Serial.begin(SERIAL_DEBUG_BAUD); // Seri port başlatma
  pinMode(buton, INPUT);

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
  butonKontrol();
  tb.loop(); // ThingsBoard döngüsü
  delay(10);  // Küçük bir gecikme
}

void butonKontrol(){
  if(digitalRead(buton) == 1){
    sendDataToThingsBoard(1);
  }
  else{
    sendDataToThingsBoard(0);
  }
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
void sendDataToThingsBoard(int butonStat) {
  String jsonData = "{\"butonStat\":" + String(butonStat) + "}";
  tb.sendTelemetryJson(jsonData.c_str());
  Serial.println("Data sent to ThingsBoard");
}
```

“Edit Mode” düğmesine ve ardından ”Add widget” düğmesine basalım. Cards kısmından “Simple value and chart card” nesnesini seçelim.

![](../assets/image-35.png){ width="224" loading=lazy }

![](../assets/image-37.png){ width="226" loading=lazy }

![](../assets/image-40.png){ loading=lazy }

Ayarları yapalım. Ardından “Ekle” düğmesine basalım.

Kaydet’e bastığımızda değerleri canlı olarak görüyorsanız işlem tamamdır.


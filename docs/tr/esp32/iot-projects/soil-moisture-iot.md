---
icon: material/cloud-upload
---

# Toprak Nemini iot.pinoo.io'da Gösterelim

Bu dökümanda Pinoo kartımıza bağlı olan toprak nem sensöründen gelen veriyi iot.pinoo.io üzerinde göstereceğiz.

&#x20;

## **Toprak Nem Sensörü Nedir?**

Toprak nem sensörü, bitkilerin bulunduğu ortamın nem seviyesini ölçmek için kullanılan bir cihazdır. Genellikle bahçecilik ve tarım uygulamalarında kullanılır. Bu sensörler, toprakta bulunan su miktarını algılayarak dijital veya analog sinyaller şeklinde veri sunar. Bu veri, bitkilerin sulama ihtiyacını belirlemekte ve su tasarrufu sağlamada yardımcı olur. Pinoo kartı gibi IoT platformlarıyla kolaylıkla entegre edilebilir, böylece uzaktan izleme ve kontrol imkanı sağlar.

&#x20;

**1.  Adım: Sensör için Gerekli Ortamı Hazırlama**

Toprak nem sensör modülünü Pinoo kartımızdaki kırmızı gözüken kapılardan birine bağlayalım. Pin numarasını not edelim.

![](../assets/image-41.png){ loading=lazy }

Aşağıdaki kodu Arduino IDE üzerine yapıştıralım.

Koddaki Wi-Fi kısımlarını ve TOKEN bilgisini girelim.

```arduino
#define toprakNem 34 // 6. kapı
// Bu kısımda 34 yazan yer sizin sensörü bağlayacağınız pindir.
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
void sendDataToThingsBoard(float isikSiddeti); // Verileri ThingsBoard'a gönderme metodu
RPC_Response ledKontrol(const RPC_Data &data);

// RPC callback tanımlamaları
const std::array<RPC_Callback, 12U> callbacks = {
  RPC_Callback{ "ledKontrol", ledKontrol }
};

#define led 16
#define toprakNem 34

int toprakNemDeger = 0;
int toprakNemYuzde = 0;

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
 toprakNemDeger = analogRead(toprakNem);  // Su seviye sensöründen veri oku
 toprakNemYuzde = map(toprakNemDeger, 0, 1023, 0, 100);
  sendDataToThingsBoard(toprakNemYuzde);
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
void sendDataToThingsBoard(int suSeviyesi) {
  String jsonData = "{\"suSeviyesi\":" + String(suSeviyesi) + "}";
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

![](../assets/image-44.png){ loading=lazy }

Ayarları yapalım. Ardından “Ekle” düğmesine basalım.

Kaydet’e bastığımızda değerleri canlı olarak görüyorsanız işlem tamamdır.


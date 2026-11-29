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

*
  1. kapıya **sıcaklık-nem sensörü**
*
  2. kapıya **LED modülü**

***

### Kartımıza Kod Yükleme

İlk olarak, aşağıdaki bilgileri kendinize göre düzenleyeceğiz:

* Wi-Fi adınız ve şifreniz
* iot.pinoo.io platformundan aldığınız cihaz erişim anahtarı (TOKEN)

```arduino
const char* WIFI_SSID = "Wi-Fi"; // Wi-Fi adı
const char* WIFI_PASSWORD = "PASS"; // Wi-Fi şifresi

const char* TB_TOKEN = "TOKEN"; // Cihaz erişim anahtarı
```

Bunları kodun ilgili yerine yazdıktan sonra, Arduino IDE üzerinden kodumuzu kartımıza yükleyeceğiz.

> Not: Arduino IDE’ye **Adafruit DHT Sensor Library** kütüphanesini yüklemeyi unutmayın.

```arduino
#include <WiFi.h>
#include <PubSubClient.h>
#include <ArduinoJson.h>
#include <DHT.h>

// ====== USER CONFIG ======
const char* WIFI_SSID = "Wi-Fi";
const char* WIFI_PASSWORD = "PASS";
const char* TB_HOST = "iot.pinoo.io"; 
const uint16_t TB_PORT = 1883;
const char* TB_TOKEN = "TOKEN";

const int LED_PIN = 17; // GPIO2 default
const int DHT_PIN = 16;   // DHT11 on GPIO16 (D16)
#define DHTTYPE DHT11
// ==========================

WiFiClient wifi;
PubSubClient mqtt(wifi);
volatile bool lightOn = false;
unsigned long lastAttr = 0;
unsigned long lastDht = 0;

DHT dht(DHT_PIN, DHTTYPE);

void ensureWiFi() {
  if (WiFi.status() == WL_CONNECTED) return;
  WiFi.mode(WIFI_STA);
  WiFi.begin(WIFI_SSID, WIFI_PASSWORD);
  unsigned long start = millis();
  while (WiFi.status() != WL_CONNECTED && millis() - start < 20000) {
    delay(250);
    Serial.print('.');
  }
  Serial.println();
}

void publishLightAttr() {
  StaticJsonDocument<96> s;
  s["light"] = lightOn;
  String out; serializeJson(s, out);
  mqtt.publish("v1/devices/me/attributes", out.c_str());
}

void publishDhtTelemetry(float temperatureC, float humidity) {
  StaticJsonDocument<128> doc;
  doc["temperature"] = temperatureC;
  doc["humidity"] = humidity;
  String out; serializeJson(doc, out);
  mqtt.publish("v1/devices/me/telemetry", out.c_str());
}

void handleRpc(char* topic, byte* payload, unsigned int length) {
  StaticJsonDocument<256> doc;
  if (deserializeJson(doc, payload, length)) return;
  const char* method = doc["method"] | "";
  if (strcmp(method, "setLight") == 0) {
    bool value = doc["params"].as<bool>();
    lightOn = value;
    digitalWrite(LED_PIN, lightOn ? HIGH : LOW);

    // reply to RPC
    String t(topic);
    int idx = t.lastIndexOf('/') + 1;
    String id = t.substring(idx);
    StaticJsonDocument<96> resp;
    resp["success"] = true;
    resp["light"] = lightOn;
    String out; serializeJson(resp, out);
    String respTopic = String("v1/devices/me/rpc/response/") + id;
    mqtt.publish(respTopic.c_str(), out.c_str());

    publishLightAttr();
  }
}

bool ensureMqtt() {
  if (mqtt.connected()) return true;
  Serial.print("Connecting to TB as "); Serial.println(TB_TOKEN);
  if (mqtt.connect("light-esp32", TB_TOKEN, nullptr)) {
    mqtt.subscribe("v1/devices/me/rpc/request/+", 1);
    Serial.println("TB connected");
    return true;
  }
  Serial.print("TB connect failed, rc="); Serial.println(mqtt.state());
  return false;
}

void setup() {
  Serial.begin(115200);
  pinMode(LED_PIN, OUTPUT);
  digitalWrite(LED_PIN, LOW);
  mqtt.setServer(TB_HOST, TB_PORT);
  mqtt.setCallback(handleRpc);
  dht.begin();
}

void loop() {
  ensureWiFi();
  if (ensureMqtt()) {
    mqtt.loop();
    // Publish temperature and humidity every 5 seconds
    if (millis() - lastDht > 5000) {
      lastDht = millis();
      float h = dht.readHumidity();
      float t = dht.readTemperature(); // Celsius
      if (!isnan(h) && !isnan(t)) {
        publishDhtTelemetry(t, h);
      } else {
        Serial.println("DHT read failed");
      }
    }
    if (millis() - lastAttr > 30000) {
      lastAttr = millis();
      publishLightAttr();
    }
  } else {
    delay(1000);
  }
}
```

### iot.pinoo.io Üzerinde Otomasyon Zinciri Kurma

* **Rule Chains** sekmesine girin.
* Sağ üstten **Import Rule Chain** seçeneğini açın.
*
![](../assets/image.png){ loading=lazy }
[https://drive.google.com/file/d/1OKPF8rEis2X1jbxAbGlE8KG50An15FdP/view?usp=sharing](https://drive.google.com/file/d/1OKPF8rEis2X1jbxAbGlE8KG50An15FdP/view?usp=sharing)

* Drive linkinden kural zinciri şemasını indirin.
*
![](../assets/image-1.png){ width="461" loading=lazy }
* Size verdiğimiz dosyayı açılan kısma sürükleyip bırakın.
* Dosya sisteme yüklendikten sonra otomasyon zinciriniz görünecek.
* Zinciri kendinize göre düzenleyebilirsiniz.
* Sağ alttaki tik işaretine basarak kaydedin.

Son olarak, **Root Rule Chain** üzerinden otomasyon zincirinizi bağlayın ve tekrar kaydedin.

***

### Sonuç

Artık sistemimiz hazır! 🎉

* Oda sıcaklığı **30 derecenin üzerine çıkarsa LED sönecek.**
* Oda sıcaklığı **30 derecenin altına düşerse LED yanacak.**

Sen hiçbir şey yapmasan bile ışık, ortamın sıcaklığına göre kendi kendine çalışacak. İşte gerçek otomasyon tam da budur!


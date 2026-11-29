# Pinoo'yu İnternete Bağlayalım! Provisioning (Wi-Fi Bağlantısı) Nedir?

## IoT Cihazları Neye Benzer? Önce Bir Hayal Edelim...

Bir cihaz düşün…<br>
**Sensörlerle çevreyi dinliyor**,<br>
Ama...<br>
**İnternete bağlı değil.**<br>
Yani bir şeyler hissediyor ama **kimseye anlatamıyor.**

İşte tam burada devreye **Provisioning** giriyor.

***

## Provisioning Nedir? (Cihaz Yapılandırması)

Provisioning, bir IoT cihazının:

* **İnternete bağlanması**,
* **Kullanıcıya özel tanımlanması**,
* Ve doğru **bulut sunucusuna (örneğin iot.pinoo.io)** yönlendirilmesi işlemidir.

Bu tıpkı:

> Yeni aldığın bir akıllı saati ilk kez kurarken,<br>
> telefonla eşleştirmen, WiFi’ye bağlaman ve hesabına tanıtman gibi düşün.

İşte biz de şimdi **Pinoo ESP32 kartımızı** kendi internet ağımıza bağlayacağız<br>
ve **iot.pinoo.io ile tanıştıracağız.**

***

## Hedefimiz Nedir?

Bu dökümanda:

Pinoo ESP32 kartımızı **internete bağlayacağız**,<br>
iot.pinoo.io üzerinde bir **cihaz ve gösterge paneli oluşturacağız**,<br>
ve her şey hazır olduğunda, kartımızla **veri göndermeye başlayacağız.**

***

### 1. iot.pinoo.io Üzerinden Cihaz Oluşturma

1. iot.pinoo.io adresine gidin.
2. Giriş yaptıktan sonra **“Cihazlar”** sekmesine tıklayın.
3. **Yeni cihaz ekle** butonuna basın.
4. Cihazınıza bir ad verin. (Örn: “Salon Kartı”)
5. Kaydettikten sonra cihaz listesinde gözükecek.

!!! info "Bilgi"

    Ayrıntılı cihaz oluşturma rehberi için [Cihaz Oluşturma](../../iot/nedir/iot.pinoo.io-nedir/cihaz-nedir-nasil-olusturulur.md) rehberine bakın.

Cihazın üzerine tıklayın, açılan sayfada:<br>
&#xNAN;**“Erişim şifresini kopyala”** butonuna basın.<br>
(Bu bizim kartın bulutla konuşabilmesi için ihtiyacı olan "şifre"dir.)

![](../assets/image-56.png){ loading=lazy }
![](../assets/resim6.png){ loading=lazy }
***

### 2. Gösterge Paneli Oluşturma

Gösterge paneli, cihazın gönderdiği verileri göreceğiniz yerdir.

1. iot.pinoo.io’da **“Gösterge Paneli”** sekmesine gidin.
2. Yeni bir panel oluşturun (örneğin: “Ev Takibi”).
3. Panelin içine **gösterge, grafik, gösterim kutusu** gibi bileşenler ekleyebilirsiniz.
4. Her bileşeni, cihazınızdaki belirli sensör verilerine bağlayabilirsiniz.

!!! info "Bilgi"

    Ayrıntılı gösterge paneli oluşturma rehberi için [Gösterge Paneli Oluşturma](../../iot/nedir/iot.pinoo.io-nedir/gosterge-paneli-nedir-nasil-olusturulur.md) rehberine bakın.

***

### 3. Gerekli Kütüphaneyi İndirme ve Arduino IDE Kurulumu

#### Kütüphane: WiFiManager

[https://drive.google.com/file/d/1xC-OsbrNNksAdynaH2v_eg3mHDbrV-sh/view?usp=sharing](https://drive.google.com/file/d/1xC-OsbrNNksAdynaH2v_eg3mHDbrV-sh/view?usp=sharing)

> WiFiManager, kartın WiFi yapılandırmasını **telefonla kolayca yapabilmenizi** sağlar.

1. Aşağıdaki bağlantıdan **WiFiManager-2.0.1.7.zip** dosyasını indirin.
2. Arduino IDE’yi açın.
3. Menüden **Sketch (Eskiz) → Include Library → Add .ZIP Library** seçin.
4. İndirdiğiniz .zip dosyasını seçin ve ekleyin.

Artık Arduino IDE, WiFiManager kütüphanesini kullanabilir.

## ESP32 Kart Kütüphanesi Kurulumu

```
https://espressif.github.io/arduino-esp32/package_esp32_index.json
```

- :material-arrow-right-circle: [IoT'e Giriş 3. Bölüm: iot.pinoo.io ile ESP32 iletişimi](../iot-videolari/iote-giris-3.-bolum-iot.pinoo.io-ile-esp32-iletisimi.md)

Yukarıdaki videoda ESP32 kart kütüphanesi kurulumu anlatılmıştır.

***

```cpp
#include <WiFi.h>
#include <WiFiManager.h>
#include <EEPROM.h>
#include <Arduino_MQTT_Client.h>
#include <ThingsBoard.h>

// Wi-Fi ve ThingsBoard ayarları
constexpr char TOKEN[] = "token";
constexpr char THINGSBOARD_SERVER[] = "iot.pinoo.io";
constexpr uint16_t THINGSBOARD_PORT = 1883U;
constexpr uint32_t MAX_MESSAGE_SIZE = 1024U;
constexpr uint32_t SERIAL_DEBUG_BAUD = 115200U;

// Donanım pinleri
#define ROLE_PIN 16
#define MOTION_PIN 17
#define LDR_PIN 36

int ldrValue = 0;
int ldrPercentage = 0;

// Bağlantı nesneleri
WiFiClient wifiClient;
Arduino_MQTT_Client mqttClient(wifiClient);
ThingsBoardSized<32> tb(mqttClient, MAX_MESSAGE_SIZE);

// Fonksiyon prototipleri
void setupWiFi();
bool reconnect();
RPC_Response roleKontrol(const RPC_Data &data);
void sendMotionToThingsBoard(bool hareketVar);
void isikSiddetiKontrol();
void sendDataToThingsBoard(float isikSiddeti);

// RPC tanımları
const std::array<RPC_Callback, 12U> callbacks = {
  RPC_Callback{ "roleKontrol", roleKontrol }
};

// Hareket takibi
bool previousMotionState = false;

void setup() {
  Serial.begin(SERIAL_DEBUG_BAUD);
  pinMode(ROLE_PIN, OUTPUT);
  pinMode(MOTION_PIN, INPUT);

  setupWiFi();
  
  analogReadResolution(10);

  // ThingsBoard MQTT bağlantısı (retry eklenmiş)
  int retry = 0;
  while (!tb.connect(THINGSBOARD_SERVER, TOKEN, THINGSBOARD_PORT) && retry < 5) {
    Serial.println("ThingsBoard'a bağlanılamadı. Tekrar deneniyor...");
    delay(2000);
    retry++;
  }
  if (retry == 5) {
    Serial.println("Bağlantı başarısız. ESP yeniden başlatılıyor...");
    delay(2000);
    ESP.restart();
  }

  // RPC aboneliği
  if (!tb.RPC_Subscribe(callbacks.cbegin(), callbacks.cend())) {
    Serial.println("RPC aboneliği başarısız. ESP yeniden başlatılıyor...");
    delay(2000);
    ESP.restart();
  }

  Serial.println("Sistem hazır.");
}

void loop() {
  if (!reconnect()) {
    return;
  }

  // Hareket kontrolü
  bool currentMotionState = digitalRead(MOTION_PIN);
  if (currentMotionState != previousMotionState) {
    previousMotionState = currentMotionState;
    sendMotionToThingsBoard(currentMotionState);
  }

  isikSiddetiKontrol();
  sendDataToThingsBoard(ldrValue);

  tb.loop();
  delay(100);
}

void setupWiFi() {
  Serial.println("WiFi eşleme başlatılıyor...");
  WiFiManager wifiManager;
  wifiManager.setTimeout(180); // 3 dakika

  // İlk kurulum dışında yorum satırında bırak
  // wifiManager.resetSettings();

  if (!wifiManager.autoConnect("Pinoo-ESP32")) {
    Serial.println("WiFi bağlantısı başarısız! ESP yeniden başlatılıyor...");
    delay(3000);
    ESP.restart();
  }

  Serial.println("WiFi bağlantısı başarılı.");
  Serial.print("IP adresi: ");
  Serial.println(WiFi.localIP());
}

bool reconnect() {
  if (WiFi.status() != WL_CONNECTED) {
    setupWiFi();
  }
  return WiFi.status() == WL_CONNECTED;
}

void isikSiddetiKontrol() {
  ldrValue = analogRead(LDR_PIN);
  ldrPercentage = map(ldrValue, 0, 1023, 0, 100);
  Serial.print("Işık Seviyesi: ");
  Serial.println(ldrValue);
}

void sendDataToThingsBoard(float isikSiddeti) {
  String jsonData = "{\"isikSiddeti\":" + String(isikSiddeti) + "}";
  tb.sendTelemetryJson(jsonData.c_str());
  Serial.println("Işık verisi gönderildi");
}

void sendMotionToThingsBoard(bool hareketVar) {
  String jsonData = "{\"hareketVar\":";
  jsonData += hareketVar ? "true" : "false";
  jsonData += "}";
  tb.sendTelemetryJson(jsonData.c_str());
  Serial.print("Hareket durumu gönderildi: ");
  Serial.println(hareketVar ? "Var" : "Yok");
}

RPC_Response roleKontrol(const RPC_Data &data) {
  int dataInt = data;
  digitalWrite(ROLE_PIN, dataInt == 1 ? HIGH : LOW);
  return RPC_Response("status", dataInt);
}

```

### 4. Örnek Kodu Arduino’ya Yapıştırın

1. Yukarıdaki örnek Arduino kodunu alın.
2. Arduino IDE’ye yapıştırın.
3. Kodun içinde şu satırı bulun:

```cpp
constexpr char TOKEN[] = "token"; // ThingsBoard erişim anahtarı
```

4. Buradaki `"token"` yazan kısmı, iot.pinoo.io’da cihaz ekranından kopyaladığınız erişim anahtarıyla değiştirin.

Kart artık iot.pinoo.io ile iletişim kurmaya hazır!

***

### 5. Kartı Bilgisayara Takın ve Kodu Yükleyin

* Arduino IDE üzerinden doğru portu seçin
* Yükle butonuna basın
* Kod başarıyla yüklendiğinde kart bekleme moduna geçecektir

***

### 6. Cihazı WiFi'ye Bağlama (Provisioning Zamanı!)

Şimdi cihazı **ilk kez internete tanıtacağız.**

#### Aşamalar:

1. Cihaz açıldığında **"WiFi yapılandır"** yazısı seri monitörde gözükecek.
2. Telefonunuzdan WiFi listesine bakın.<br>
   ➤ **“Pinoo...”** ile başlayan bir ağ göreceksiniz.
3. Bu ağa bağlanın.
4. Telefon tarayıcınızda otomatik olarak bir arayüz açılacak.<br>
   (Açılmazsa 192.168.4.1 adresine girin.)
![](../assets/screenshot-2025-07-03-14-59-33-026-com-google-android-captiveportallogin.jpg){ width="188" loading=lazy }
WiFi Yapılandır butonuna basın. Pinoo WiFi ağlarını arıyacak. Kendi ağınızı seçin, şifrenizi girin ve Bağlan butonuna basın.
![](../assets/screenshot-2025-07-03-14-59-55-920-com-google-android-captiveportallogin.jpg){ width="188" loading=lazy }
***

### Provisioning’in Gerçek Hayattaki Önemi

Provisioning işlemi, cihazın:

* **Kime ait olduğunu bilmesi**,
* **Hangi ağa bağlanacağını öğrenmesi**,
* Ve **doğru platforma veri göndermeyi öğrenmesi** demektir.

Tıpkı bir çalışanın işe başladığında:

* Kimlik alması,
* Ofis ağlarına bağlanması,
* Görev tanımı yapılması gibi.

**Cihaz da internete "kabul edilir" hale gelir.**

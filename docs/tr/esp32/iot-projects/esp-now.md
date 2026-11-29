---
icon: material/access-point
---

# ESP Now Nedir?

## ESP-NOW ile ESP32 Cihazları Arasında Kablosuz LED Kontrolü

### ESP-NOW Nedir?

**ESP-NOW**, Espressif tarafından geliştirilen ve özellikle ESP8266 ile ESP32 cihazlarında kullanılan, düşük güç tüketimli ve hızlı iletişim sağlayan kablosuz bir haberleşme protokolüdür. Geleneksel Wi-Fi bağlantılarının aksine, internet bağlantısı gerekmeden cihazlar arası doğrudan iletişimi mümkün kılar.

#### Temel Özellikleri:

* **Düşük güç tüketimi:** Pil ile çalışan sistemler için idealdir.
* **Çoklu cihaz desteği:** Bir cihaz aynı anda birden fazla cihaza veri gönderebilir/alabilir.
* **Düşük gecikme:** Gerçek zamanlı uygulamalarda hızlı tepki sağlar.
* **Güvenli veri iletimi:** Şifreleme desteği ile güvenli iletişim sağlar.
* **Wi-Fi ağına gerek yok:** SSID ve parola gerekmeden cihazlar haberleşebilir.

***

### Proje: Buton ile LED Kontrolü

Bu projede iki adet **Pinoo ESP32** kartı kullanacağız. Amaç, bir karttaki butona basıldığında diğer karttaki LED’in yanmasıdır.

#### Gerekli Malzemeler:

* 2x ESP32 Pinoo
* 1x Buton
* 1x LED
* Bağlantı kabloları

***

### Donanım Bağlantıları

#### Verici Kart (Buton):

* **GPIO16 (1. kapı)**
*
![](../assets/sema-2.png){ width="375" loading=lazy }
***

#### Alıcı Kart (LED):

* **GPIO16 (1. kapı)**
*
![](../assets/sema-1.png){ width="375" loading=lazy }
***

### 1. Adım: Alıcı Kartın Kodu

İlk olarak alıcı karta aşağıdaki kodu yükleyin ve **Seri Monitör** üzerinden kartın MAC adresini (örneğin `C8:F0:9E:9E:0B:D0`) kopyalayın.

```cpp
#include <esp_now.h>
#include <WiFi.h>

#define LED_PIN 16

typedef struct {
  bool buttonPressed;
} struct_message;

struct_message incomingData;

void onDataRecv(const esp_now_recv_info_t *recv_info, const uint8_t *data, int len) {
  if (len == sizeof(incomingData)) {
    memcpy(&incomingData, data, len);
    Serial.print("Buton durumu: ");
    Serial.println(incomingData.buttonPressed ? "BASILI" : "DEĞİL");

    digitalWrite(LED_PIN, incomingData.buttonPressed ? HIGH : LOW);
  }
}

void setup() {
  Serial.begin(115200);
  pinMode(LED_PIN, OUTPUT);
  digitalWrite(LED_PIN, LOW);

  WiFi.mode(WIFI_STA);
  WiFi.disconnect();

  if (esp_now_init() != ESP_OK) {
    Serial.println("ESP-NOW başlatılamadı");
    return;
  }

  Serial.print("MAC Adresiniz: ");
  Serial.println(WiFi.macAddress()); // Verici koduna eklenecek adres

  esp_now_register_recv_cb(onDataRecv);
}

void loop() {
  // Sürekli dinleme yapılıyor
}
```

***

### 2. Adım: Verici Kartın Kodu

Aşağıdaki kodda, biraz önce kopyaladığınız **alıcı kartın MAC adresini** aşağıdaki satıra kendi kartınıza uygun şekilde yazın:

```cpp
uint8_t receiverMac[] = {0xC8, 0xF0, 0x9E, 0x9E, 0x0B, 0xD0}; // Kendi alıcı MAC adresiniz
```

#### Verici Kartın Kodu:

```cpp
#include <esp_now.h>
#include <WiFi.h>

#define BUTTON_PIN 16

// Alıcı ESP32'nin MAC adresini buraya yazın
uint8_t receiverMac[] = {0xC8, 0xF0, 0x9E, 0x9E, 0x0B, 0xD0};

bool lastButtonState = HIGH;

typedef struct {
  bool buttonPressed;
} struct_message;

struct_message myData;

void setup() {
  Serial.begin(115200);
  pinMode(BUTTON_PIN, INPUT_PULLUP);  // Dahili pull-up aktif

  WiFi.mode(WIFI_STA);
  WiFi.disconnect();

  if (esp_now_init() != ESP_OK) {
    Serial.println("ESP-NOW başlatılamadı");
    return;
  }

  esp_now_peer_info_t peerInfo = {};
  memcpy(peerInfo.peer_addr, receiverMac, 6);
  peerInfo.channel = 0;
  peerInfo.encrypt = false;

  if (esp_now_add_peer(&peerInfo) != ESP_OK) {
    Serial.println("Peer eklenemedi");
    return;
  }

  Serial.println("Verici hazır!");
}

void loop() {
  bool buttonState = digitalRead(BUTTON_PIN);

  if (buttonState != lastButtonState) {
    lastButtonState = buttonState;

    myData.buttonPressed = (buttonState == LOW); // Buton basılıysa true

    esp_err_t result = esp_now_send(receiverMac, (uint8_t *)&myData, sizeof(myData));
    Serial.println(result == ESP_OK ? "Mesaj gönderildi" : "Gönderme hatası!");

    delay(200); // Buton bouncing süresi
  }
}
```

***

### Sonuç

Her iki karta yukarıdaki kodlar yüklendikten ve devre bağlantıları yapıldıktan sonra:

* **Verici karttaki butona basıldığında**,
* **Alıcı karttaki LED yanacak**,
* **Buton bırakıldığında LED sönecektir**.


---
icon: material/chart-line
---

# Pinoo Moto'dan Gelen Veriyi iot.pinoo.io'da Göstermek

Bu uygulamada, Pinoo Moto'ya bağlı bir sensörden (örneğin **Kapı 3**'e takılı **Işık/LDR Sensörü**) aldığımız ortam verilerini ESP-01 Wi-Fi köprüsü aracılığıyla **iot.pinoo.io** platformuna aktaracak; web üzerinden anlık hız kadranı (gauge) ve geçmiş grafikleriyle görselleştireceğiz.

Ayrıca web paneli üzerindeki kontrol bileşenleriyle (switch ve kaydırıcı) Pinoo Moto üzerindeki **DC Motoru**, **Dahili Buzzer**'ı ve **RGB LED**'i uzaktan kontrol edeceğiz.

***

## 1. Uygulama Mimarisi

```mermaid
sequenceDiagram
    participant Sensor as Pinoo Sensör (LDR)
    participant Moto as Pinoo Moto (ATmega328P)
    participant ESP as ESP-01 (SmartProv Köprü)
    participant TB as iot.pinoo.io (Dashboard)

    Note over Sensor,Moto: Her 3 saniyede bir ölçüm
    Sensor->>Moto: Işık Seviyesi (Örn: %82)
    Moto->>ESP: Serial: {"light": 82}
    ESP->>TB: MQTT Telemetry (v1/devices/me/telemetry)
    TB->>TB: Gösterge & Grafik Canlı Güncellenir
    
    Note over TB,Moto: Uzaktan Motor / Eyleyici Kontrolü (RPC)
    TB->>ESP: MQTT RPC: {"method":"setMotor","params":200}
    ESP->>Moto: Serial: RPC:1:{"method":"setMotor","params":200}
    Moto->>Moto: handleRpc() -> DC Motor 200 Hızında Döner!
    Moto->>ESP: Serial: RPC_RESP:1:{"status":"ok"}
    ESP->>TB: MQTT Response: v1/devices/me/rpc/response/1
```

***

## 2. Pinoo Moto Arduino Kodu (İstemci & RPC Yöneticisi)

Tüm robotik zeka ve eyleyici kontrolü Pinoo Moto'nun içerisindedir. ESP-01 sadece köprü görevi gördüğünden, yeni bir motor veya sensör eklediğinde yalnızca Pinoo Moto kodunu güncellemen yeterlidir!

!!! danger "Önemli"

    **ÖNEMLİ HATIRLATMA:** Kodu Pinoo Moto kartına USB ile yüklerken **ESP-01 modülünü soketinden geçici olarak çıkar.** Yükleme tamamlandıktan sonra ESP-01'i tekrar yerine tak.

Kod, SDK içindeki `examples/Pinoo_Moto/ThingsBoard_ESP01/PinooMoto_ThingsBoard_Client` örneğiyle birebir aynıdır (Pinoo SDK 1.0.5 ve üzeri). Arduino IDE'de **Dosya > Örnekler > Pinoo > Pinoo\_Moto > ThingsBoard\_ESP01** altından da açabilirsin.

```cpp
/**
 * @file PinooMoto_ThingsBoard_Client.ino
 * @brief Pinoo Moto için Akıllı ThingsBoard İstemcisi ve RPC Yöneticisi
 * 
 * Bu yazılım Pinoo Moto kartına (ATmega328P) yüklenir.
 * Kart üzerindeki ESP-01 modülü (SmartProv ile programlanmış) ile Seri Port (9600 Baud)
 * üzerinden konuşur.
 * 
 * ÇALIŞMA PRENSİBİ:
 * 1. ESP-01 tarafı tamamen "şeffaf köprüdür"; Wi-Fi ve ThingsBoard bağlantısını yönetir.
 * 2. Pinoo Moto tarafı ise tüm robotik mantığı ve RPC tanımlamalarını barındırır:
 *    - Sensör verilerini okur ve JSON formatında ESP-01'e aktarır (Telemetri Gönderimi).
 *    - ThingsBoard'dan gelen uzaktan kontrol komutlarını (RPC) ayrıştırır ve motorları/eyleyicileri çalıştırır.
 *    - İstenirse ThingsBoard'a RPC cevabı (response) döner.
 *    - Kart üzerindeki bir durumdan veya butondan ESP-01'in Wi-Fi ayarlarını sıfırlayabilir ("SYS:RESET_WIFI").
 * 3. Kart Pinoo Kontrol Merkezi ile aktive edildiyse iot.pinoo.io token'ı Pinoo Moto'nun
 *    EEPROM'unda durur. Bu yazılım onu ESP-01'e "SYS:TOKEN:<token>" satırıyla verir; böylece
 *    ESP-01 kurulum sayfasında token kutusu boş bırakılabilir (aktivasyon token'ı önceliklidir).
 * 4. Pinoo Kontrol Merkezi aktivasyonu dahili Bluetooth modülü (JDY-23) üzerinden yapılır:
 *    PCC "Z#" (seri numarası), "K?#" (token var mı) ve "K<token>#" (token'ı kaydet) gönderir,
 *    yanıtlar da '#' ile biter. Bu yazılım yüklüyken ayrı aktivasyon yazılımı gerekmez.
 * 5. RGB LED durumları: turuncu = ESP-01 kurulum modunda, yeşil flaş = iot.pinoo.io'ya bağlandı,
 *    kırmızı flaş = bağlantı reddedildi/koptu, mor = ESP-01'de token yok (kart aktive edilmemiş).
 * 
 * ÖNEMLİ:
 * Pinoo Moto'ya bu kodu yüklerken ESP-01 modülü kart soketinden GEÇİCİ OLARAK ÇIKARILMALIDIR!
 * Yükleme bittikten sonra ESP-01 yerine takılmalıdır.
 * 
 * @author Pinoo Robotics
 */

#include <Pinoo.h>
#include <EEPROM.h>
#include <avr/boot.h>

// =============================================================================
// DONANIM VE BİLEŞEN TANIMLAMALARI
// =============================================================================

// Door 3'e bağlı LDR (Işık Sensörü)
Pinoo_Ldr ldr(DOOR3);

// Pinoo Moto üzerindeki Dahili Pasif Buzzer (Pin 8)
Pinoo_Buzzer buzzer(PINOO_MOTO_INTERNAL_BUZZER);

// Pinoo Moto üzerindeki Dahili RGB LED (Pin 9)
Pinoo_RgbLed rgb(PINOO_MOTO_INTERNAL_RGB, 2);

// Motor 1 (DC Motor Kontrolü için)
Pinoo_DcMotor motor1(MOTOR1);

// Son verilen komutların durumu (ThingsBoard "get" sorgularına yanıt vermek için)
// Last commanded state (used to answer ThingsBoard "get" requests)
int  motorSpeed = 0;        // -255 .. 255
bool buzzerOn   = false;
bool ledOn      = false;

// Telemetri gönderim periyodu (ms)
const unsigned long TELEMETRY_INTERVAL = 3000;
unsigned long lastTelemetryTime = 0;

// =============================================================================
// RPC (UZAKTAN KONTROL) KOMUT YÖNETİCİSİ (RPC DISPATCHER)
// =============================================================================
/**
 * ThingsBoard platformundan gelen RPC komutları burada işlenir.
 * Yeni bir kontrol eklemek istediğinizde (örn: servo, diğer motorlar)
 * sadece bu fonksiyona yeni bir "else if" eklemeniz yeterlidir!
 */
bool handleRpc(String requestId, String method, String params) {
  bool handled = false;  // Komut tanındı ve uygulandı mı? / Was the command recognised and applied?
  bool resetRequested = false;
  String reply = "";     // Boşsa {"status":"ok"} / {"status":"error"} döner / empty -> status JSON

  // 1. DC Motor Hız ve Yön Kontrolü
  // Örnek ThingsBoard çağrısı: method = "setMotor", params = 150 (-255 ile 255 arası)
  if (method.equalsIgnoreCase("setMotor") || method.equalsIgnoreCase("motorSpeed")) {
    int speed = params.toInt();
    motor1.setSpeed(speed);
    motorSpeed = constrain(speed, -255, 255);
    handled = true;
  }
  // 2. Motor Durdurma
  else if (method.equalsIgnoreCase("stopMotor")) {
    motor1.stop();
    motorSpeed = 0;
    handled = true;
  }
  // 3. Buzzer Kontrolü (Aç/Kapat veya Frekans)
  // Örnek: method = "setBuzzer", params = true / false / 1 / 0 / 1500
  else if (method.equalsIgnoreCase("setBuzzer")) {
    if (params == "true" || params == "1") {
      buzzer.playTone(1000); // 1000 Hz ses üret
      buzzerOn = true;
    } else if (params == "false" || params == "0") {
      buzzer.stop();
      buzzerOn = false;
    } else {
      // Sayısal frekans verildiyse o tonda çal
      int freq = params.toInt();
      if (freq > 0) { buzzer.playTone(freq); buzzerOn = true; }
      else { buzzer.stop(); buzzerOn = false; }
    }
    handled = true;
  }
  // 4. Dahili RGB LED Renk Kontrolü
  else if (method.equalsIgnoreCase("setLed")) {
    if (params == "true" || params == "1") {
      rgb.setColorAll(0, 255, 0); // Yeşil
      ledOn = true;
      handled = true;
    } else if (params == "false" || params == "0") {
      rgb.clear();
      ledOn = false;
      handled = true;
    } else if (params.equalsIgnoreCase("red") || params.equalsIgnoreCase("kirmizi")) {
      rgb.setColorAll(255, 0, 0);
      ledOn = true;
      handled = true;
    } else if (params.equalsIgnoreCase("blue") || params.equalsIgnoreCase("mavi")) {
      rgb.setColorAll(0, 0, 255);
      ledOn = true;
      handled = true;
    }
  }
  // 5. Uzaktan Wi-Fi / Token Ayarlarını Sıfırlama (Provisioning Moduna Alma)
  else if (method.equalsIgnoreCase("resetWifi")) {
    // Önce yanıtı gönder, sonra sıfırla (ESP-01 sıfırlamada yeniden başlar, yanıt kaybolmasın)
    // Send the reply first, then reset (the ESP-01 restarts on reset)
    resetRequested = true;
    handled = true;
  }
  // 6. Durum sorguları (ThingsBoard widget'larının "Get value method" alanı için)
  //    Anahtar/Düğme widget'ı başlangıçta mevcut değeri sorar. Yanıt düz değerdir.
  else if (method.equalsIgnoreCase("getMotor")) {
    reply = String(motorSpeed);
    handled = true;
  }
  else if (method.equalsIgnoreCase("getBuzzer")) {
    reply = buzzerOn ? "true" : "false";
    handled = true;
  }
  else if (method.equalsIgnoreCase("getLed")) {
    reply = ledOn ? "true" : "false";
    handled = true;
  }
  else if (method.equalsIgnoreCase("getLight")) {
    reply = String(ldr.getLightPercentage());
    handled = true;
  }

  // ThingsBoard'a RPC yanıtı (Response) döndür
  // Format: RPC_RESP:<requestId>:<payload>
  // Komut tanınmadıysa "error" döner, böylece ThingsBoard hatayı görebilir.
  if (requestId.length() > 0) {
    Serial.print("RPC_RESP:");
    Serial.print(requestId);
    Serial.print(":");
    if (reply.length() > 0) {
      Serial.println(reply);
    } else {
      Serial.println(handled ? "{\"status\":\"ok\"}" : "{\"status\":\"error\"}");
    }
  }

  if (resetRequested) {
    Serial.flush();
    delay(300);
    Serial.println("SYS:RESET_WIFI");
    rgb.setColorAll(0, 0, 255);
  }
  return handled;
}

// =============================================================================
// JSON DEĞER OKUYUCU (JSON VALUE READER)
// =============================================================================
/**
 * {"method":"setMotor","params":180} gibi bir satırdan verilen anahtarın değerini döndürür.
 * - Alanların sırası fark etmez ("params" "method"tan önce gelebilir).
 * - Sayı, true/false ve metin değerlerini okur (tırnaklar kaldırılır).
 * - İç içe nesne ya da dizi değerini ham metin olarak döndürür ({r:255,g:0} gibi).
 * Reads the value of a key from a one-line JSON object. Key order does not matter.
 */
String jsonValue(const String& payload, const char* key) {
  char needle[24];
  snprintf(needle, sizeof(needle), "\"%s\":", key);

  int i = payload.indexOf(needle);
  if (i == -1) return "";
  i += strlen(needle);
  while (i < (int)payload.length() && payload[i] == ' ') i++;

  int depth = 0;
  bool inString = false;
  int j = i;
  for (; j < (int)payload.length(); j++) {
    char c = payload[j];
    if (c == '"') inString = !inString;
    if (inString) continue;
    if (c == '{' || c == '[') depth++;
    else if (c == '}' || c == ']') {
      if (depth == 0) break;  // Üst nesnenin sonu / end of the outer object
      depth--;
    }
    else if (c == ',' && depth == 0) break;
  }

  String value = payload.substring(i, j);
  value.replace("\"", "");
  value.trim();
  return value;
}

// =============================================================================
// AKTİVASYON TOKEN'I (ACTIVATION TOKEN)
// =============================================================================
// Pinoo Kontrol Merkezi aktivasyonu token'ı EEPROM'un sonuna yazar:
// 956-957 'P','T' işareti, 958 uzunluk, 959'dan itibaren token.
// The activation stores the token at the end of EEPROM (see layout above).
const int TOKEN_ADRES = 956;

String aktivasyonToken() {
  if (EEPROM.read(TOKEN_ADRES) != 'P' || EEPROM.read(TOKEN_ADRES + 1) != 'T') return "";
  uint8_t n = EEPROM.read(TOKEN_ADRES + 2);
  if (n == 0 || n > 64) return "";
  String t;
  for (uint8_t i = 0; i < n; i++) t += (char)EEPROM.read(TOKEN_ADRES + 3 + i);
  return t;
}

// Aktivasyon (PCC) için kartın seri numarası: ATmega328P imza satırı, 18 hex.
// Board serial for activation: ATmega328P signature row, 18 hex digits.
String seriNumarasi() {
  String s;
  for (uint8_t i = 0; i < 10; i++) {
    if (i == 6) continue;  // 0x14 atlanır / skipped
    uint8_t b = boot_signature_byte_get(0x0E + i);
    if (b < 0x10) s += '0';
    s += String(b, HEX);
  }
  s.toUpperCase();
  return s;
}

bool tokenKaydet(const String& t) {
  if (t.length() == 0 || t.length() > 64) return false;
  EEPROM.update(TOKEN_ADRES, 'P');
  EEPROM.update(TOKEN_ADRES + 1, 'T');
  EEPROM.update(TOKEN_ADRES + 2, (uint8_t)t.length());
  for (uint8_t i = 0; i < t.length(); i++) EEPROM.update(TOKEN_ADRES + 3 + i, t[i]);
  return aktivasyonToken() == t;
}

// Token'ı ESP-01'e ver (kartta token yoksa bir şey göndermez).
// Give the token to the ESP-01 (sends nothing if the board has no token).
void tokenGonder() {
  String t = aktivasyonToken();
  if (t.length() == 0) return;
  Serial.print("SYS:TOKEN:");
  Serial.println(t);
}

// =============================================================================
// GELEN SERİ VERİLERİ AYRIŞTIRICI (PARSER)
// =============================================================================
void processIncomingSerial(String line) {
  // PCC aktivasyon komutları (JDY-23 üzerinden): Z#, K?#, K<token>#
  // PCC activation commands over the built-in Bluetooth (JDY-23)
  if (line.endsWith("#")) {
    String k = line.substring(0, line.length() - 1);
    if (k == "Z") {
      Serial.println("Z" + seriNumarasi() + "#");
    } else if (k == "K?") {
      Serial.println(aktivasyonToken().length() > 0 ? "K1#" : "K0#");
    } else if (k.length() > 1 && k[0] == 'K') {
      bool ok = tokenKaydet(k.substring(1));
      Serial.println(ok ? "KOK#" : "KERR#");
      if (ok) tokenGonder();  // ESP-01 yeni token'la hemen bağlansın
    }
    return;
  }
  // Format: RPC:<requestId>:<json_payload>
  // Örn: RPC:1:{"method":"setMotor","params":180}
  if (line.startsWith("RPC:")) {
    int firstColon = line.indexOf(':');
    int secondColon = line.indexOf(':', firstColon + 1);

    if (secondColon != -1) {
      String requestId = line.substring(firstColon + 1, secondColon);
      String payload = line.substring(secondColon + 1);

      // Metod ve parametreyi JSON içerisinden ayrıştır (alan sırası fark etmez)
      String method = jsonValue(payload, "method");
      String params = jsonValue(payload, "params");

      if (method.length() > 0) {
        handleRpc(requestId, method, params);
      }
    }
  }
  // ESP-01 açıldı, Wi-Fi'ye bağlandı ya da token istiyor: aktivasyon token'ını ver
  // ESP-01 started, joined Wi-Fi or needs a token: hand over the activation token
  else if (line == "[PINOO_MOTO_ESP01_SMARTPROV_START]" ||
           line == "[STATUS:WIFI_CONNECTED]" ||
           line == "[ERROR:TB_TOKEN_EMPTY]") {
    tokenGonder();
    // Kartta da token yoksa mor yak: kart henüz aktive edilmemiş
    if (line == "[ERROR:TB_TOKEN_EMPTY]" && aktivasyonToken().length() == 0) rgb.setColorAll(120, 0, 255);
  }
  // ESP-01 Durum Bildirimleri
  else if (line == "[STATUS:SETUP_MODE]") {
    // ESP-01 kurulum modunda (AP açık); RGB LED'i turuncu yaparak kullanıcıya bildir
    // (NeoPixel'de yeşil bileşen 100'ün üstünde sarıya kaçar, bu yüzden 40)
    rgb.setColorAll(255, 40, 0);
  }
  else if (line == "[STATUS:TB_CONNECTED]") {
    // ThingsBoard'a başarıyla bağlandı; yeşil flaş
    rgb.setColorAll(0, 255, 0);
    delay(200);
    rgb.clear();
  }
  else if (line.startsWith("[ERROR:TB_CONNECT_FAILED")) {
    // Sunucu bağlantıyı reddetti (yanlış/eski token ya da ağ sorunu); kırmızı flaş
    rgb.setColorAll(255, 0, 0);
    delay(200);
    rgb.clear();
  }
  else if (line == "[STATUS:TB_DISCONNECTED]") {
    // Bağlantı koptu; kırmızı flaş
    rgb.setColorAll(255, 0, 0);
    delay(200);
    rgb.clear();
  }
}

// =============================================================================
// SETUP
// =============================================================================
void setup() {
  // ESP-01 ile haberleşme (9600 baud)
  Serial.begin(9600);

  // Donanımları başlat
  ldr.begin();
  buzzer.begin();
  rgb.begin();
  rgb.setBrightness(40);
  rgb.clear();
  motor1.begin();

  // Açılış LED efekti (Mavi)
  rgb.setColorAll(0, 0, 255);
  delay(400);
  rgb.clear();

  // ESP-01 Pinoo Moto'dan önce açılmış olabilir; token'ı bir kez de burada ver
  // The ESP-01 may have started first; hand over the token once here as well
  tokenGonder();
}

// =============================================================================
// LOOP
// =============================================================================
void loop() {
  // 1. TELEMETRİ GÖNDERİMİ (Sensör Verilerini ThingsBoard'a Aktar)
  unsigned long currentMillis = millis();
  if (currentMillis - lastTelemetryTime >= TELEMETRY_INTERVAL) {
    lastTelemetryTime = currentMillis;

    int lightPercentage = ldr.getLightPercentage();

    // Veriyi standart JSON satırı olarak ESP-01'e gönder
    // ESP-01 bu satırı doğrudan ThingsBoard telemetri konusuna basar.
    Serial.print("{\"light\":");
    Serial.print(lightPercentage);
    Serial.println("}");
  }

  // 2. GELEN KOMUTLARI DİNLE (ThingsBoard RPC -> ESP-01 -> Pinoo Moto)
  while (Serial.available()) {
    String line = Serial.readStringUntil('\n');
    line.trim();
    if (line.length() > 0) {
      processIncomingSerial(line);
    }
  }
}
```

### Desteklenen RPC komutları

| Method                          | `params`                                                                        | Ne yapar?                                                       | Yanıt                                                     |
| ------------------------------- | ------------------------------------------------------------------------------- | --------------------------------------------------------------- | --------------------------------------------------------- |
| `setMotor` (ya da `motorSpeed`) | `-255` … `255`                                                                  | `MOTOR1` hız ve yönünü ayarlar.                                 | `{"status":"ok"}`                                         |
| `stopMotor`                     | gerekmez                                                                        | `MOTOR1`'i durdurur.                                            | `{"status":"ok"}`                                         |
| `setBuzzer`                     | `true` / `1` (1000 Hz), `false` / `0` (kapat) ya da frekans (Hz)                | Dahili buzzer'ı çalar ya da susturur.                           | `{"status":"ok"}`                                         |
| `setLed`                        | `true` / `1` (yeşil), `false` / `0` (kapat), `red` / `kirmizi`, `blue` / `mavi` | Dahili RGB LED rengini ayarlar.                                 | `{"status":"ok"}`. Tanınmayan renkte `{"status":"error"}` |
| `resetWifi`                     | gerekmez                                                                        | ESP-01'in Wi-Fi ve token ayarlarını siler, kurulum moduna alır. | `{"status":"ok"}`                                         |
| `getMotor`                      | gerekmez                                                                        | Son verilen motor hızını döndürür.                              | Sayı, örn. `120`                                          |
| `getBuzzer`                     | gerekmez                                                                        | Buzzer açık mı?                                                 | `true` / `false`                                          |
| `getLed`                        | gerekmez                                                                        | RGB LED açık mı?                                                | `true` / `false`                                          |
| `getLight`                      | gerekmez                                                                        | Işık yüzdesini (LDR) anlık okur.                                | Sayı, örn. `82`                                           |
| (başka bir ad)                  |                                                                                 | Hiçbir şey yapmaz.                                              | `{"status":"error"}`                                      |

!!! info "Bilgi"

    Anahtar ve Knob widget'ları açılışta mevcut değeri sorar. Widget ayarlarında **Get value method** alanına `getBuzzer` (anahtar) ya da `getMotor` (kaydırıcı) yaz. Boş bırakırsan widget `getValue` çağırır, kart tanımadığı için `{"status":"error"}` döner ve widget zaman aşımı gösterebilir. Yeni bir kontrol (örneğin servo) eklemek için koddaki `handleRpc()` fonksiyonuna bir `else if` eklemen yeterlidir. Tanınmayan komutlar `{"status":"error"}` döndürür, böylece panelde hata görünür.

***

## 3. iot.pinoo.io Panelinde Dashboard Oluşturma

Pinoo Moto'dan gelen verileri canlı olarak izleyebilmek için kontrol paneli (Dashboard) oluşturalım:

1. [iot.pinoo.io](https://iot.pinoo.io) adresinde hesabına giriş yap.
2. Sol menüden **Gösterge Panelleri (Dashboards)** sekmesine tıkla.
3. Sağ üstteki **+** simgesine tıklayıp **Yeni Gösterge Paneli Oluştur**'u seç.
4. Başlık kısmına `Pinoo Moto Kontrol Paneli` yazıp **Ekle** butonuna bas.
5. Oluşturduğun paneli aç ve sağ alttaki turuncu renkli **Kalem (Düzenle)** simgesine tıkla.

***

## 4. Gösterge (Widget) Ekleme Adımları

!!! warning "Dikkat"

    Her widget'ın **Hedef cihaz (Target device)** alanında **Pinoo Moto cihazını** seçtiğinden emin ol. Başka bir cihaz (örneğin bir ESP32 cihazı) seçiliyse komutlar o cihaza gider, Moto cevap vermez ve widget "İstek zaman aşımına uğradı" hatası gösterir.

### Widget 1: Hız Kadranı / Gauge (Anlık Işık Seviyesi)

1. **Yeni Widget Ekle** butonuna tıkla.
2. **Koleksiyon Seç:** `Analog gauges` veya `Digital gauges` seçeneğini seç.
3. Beğendiğin bir kadran modelini tıkla.
4. **Veri Kaynağı:** Cihaz -> Cihazını seç -> İstemci/Telemetri Anahtarı: `light`. Birim: `%` (Min: 0, Maks: 100).
5. **Ekle** butonuna bas.

### Widget 2: Zaman Serisi Çizgi Grafiği (Işık Değişimi Geçmişi)

1. **Yeni Widget Ekle** butonuna tıkla.
2. **Koleksiyon Seç:** `Timeseries` -> **Timeseries Line Chart** modelini seç.
3. Veri kaynağı olarak cihazını ve `light` anahtarını bağla.
4. Son dakikalardaki değişim grafiğini canlı izle.

### Widget 3: Uzaktan Buzzer Açma/Kapama (Switch Control)

1. **Yeni Widget Ekle** butonuna tıkla.
2. **Koleksiyon Seç:** `Control widgets` -> **Switch Control** (Açma/Kapama Anahtarı) seç.
3. **Hedef Cihaz:** Pinoo Moto cihazını seç.
4. **RPC Ayarları:**
   * **Set value method:** `setBuzzer`
   * **Get value method:** `getBuzzer` (boş bırakma, yoksa widget zaman aşımı gösterir)
5. **Ekle** butonuna bas.

### Widget 4: Uzaktan Motor Hız Kaydırıcısı (Knob / Slider)

1. **Yeni Widget Ekle** butonuna tıkla.
2. **Koleksiyon Seç:** `Control widgets` -> **Knob Control** veya **Slider** seç.
3. **RPC Ayarları:**
   * **Set value method:** `setMotor`
   * **Get value method:** `getMotor`
   * **Minimum:** `-255` (Geri tam hız) | **Maksimum:** `255` (İleri tam hız)
4. Kaydet. Artık ekrandan motor hızını canlı ayarlayabilirsin!

### Widget 5 (isteğe bağlı): RPC Debug Terminal

Komutları widget kurmadan denemek için **Control widgets** altından **RPC debug terminal** ekleyebilirsin. Hedef cihaz olarak Pinoo Moto'yu seç ve şu biçimde komut yaz: `<method> <params>`. Örnekler:

```
setMotor 120
getMotor
resetWifi
```

`setMotor params 120` gibi yazarsan `params` metni parametre olarak gider. Yalnızca method ve değeri yaz.

***

## 5. Canlı Test ve Doğrulama

1. Pinoo Moto kartına enerji ver.
2. ESP-01 modülü birkaç saniye içerisinde Wi-Fi ağına ve **iot.pinoo.io** sunucusuna bağlanır (Bağlantı kurulduğunda Pinoo Moto'daki RGB LED kısa bir an yeşil yanıp söner).
3. Bilgisayar veya telefonundan **Pinoo Moto Kontrol Paneli**'ni aç.
4. **Işık Seviyesi:** LDR üzerine gölge yaptığında kadrandaki ve grafikteki değerin düştüğünü gör.
5. **Buzzer:** Anahtarı açtığında dahili buzzer'ın çaldığını test et.
6. **Motor:** Kaydırıcıyı hareket ettirdiğinde Motor 1 kanalına bağlı DC motorun hızlandığını ve yön değiştirdiğini gözlemle.

***

## 6. Sorun Giderme Rehberi

| Sorun                                                     | Olası Neden                                                         | Çözüm                                                                                                                      |
| --------------------------------------------------------- | ------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------- |
| **Pinoo Moto'ya kod yüklenirken hata veriyor (`stk500`)** | ESP-01 sokette takılıdır.                                           | ESP-01'i soketten çıkarıp kodu yükle, ardından geri tak.                                                              |
| **Pinoo Moto RGB LED turuncu yanıyor**                    | ESP-01 kurulum (AP) modundadır.                                     | Telefonundan `Pinoo_Moto_IoT_XXXX` Wi-Fi ağına bağlanıp Wi-Fi ve Token bilgilerini kaydet.                             |
| **iot.pinoo.io üzerinde veri güncellenmiyor**             | Token yanlıştır veya internet bağlantısı kopmuştur.                 | Cihaz token'ını doğrulamak için GPIO0'ı 3 sn basılı tutup veya Seri porttan `SYS:RESET_WIFI` yollayıp portalı tekrar aç. |
| **ESP-01 Wi-Fi'a bağlanamıyor**                           | 5 GHz ağa bağlanılmaya çalışılıyordur.                              | ESP-01 yalnızca **2.4 GHz** Wi-Fi ağlarını destekler. Modemin 2.4 GHz yayınına bağlan.                                   |
| **Telemetri gitmiyor ama Wi-Fi bağlı**                    | Seri port baud hızı uyuşmuyordur.                                   | Her iki kodda da `Serial.begin(9600)` hızının kullanıldığından emin ol.                                                  |
| **Widget "İstek zaman aşımına uğradı" diyor**             | Widget'ın hedef cihazı yanlıştır ya da **Get value method** boştur. | Widget'ta **Hedef cihaz** olarak Pinoo Moto'yu seç, **Get value method** alanına `getBuzzer` / `getMotor` yaz.         |

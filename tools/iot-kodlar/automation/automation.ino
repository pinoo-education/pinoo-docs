#include <Pinoo.h>
#include <WiFi.h>
#include <Arduino_MQTT_Client.h>
#include <ThingsBoard.h>

// ---- Bu üç satırı kendi bilgilerinle değiştir ----
const char* WIFI_ADI   = "Wi-Fi Adınız";
const char* WIFI_SIFRE = "Wi-Fi Şifreniz";
const char* TOKEN      = "Cihaz Token";   // iot.pinoo.io'daki cihazının erişim anahtarı
// ---------------------------------------------------

const char* SUNUCU = "iot.pinoo.io";
const uint16_t PORT = 1883;

// Modüller
Pinoo_TempHumidity dht(DOOR1);  // Sıcaklık-nem sensörü Kapı 1'de
Pinoo_Led led(DOOR2);           // LED Kapı 2'de

WiFiClient wifiIstemcisi;
Arduino_MQTT_Client mqttIstemcisi(wifiIstemcisi);
ThingsBoard tb(mqttIstemcisi);

bool isikAcik = false;
unsigned long sonOlcum = 0;

// Kural zinciri (otomasyon) sıcaklığa göre bu komutu gönderir:
// setLight(true) -> LED yanar, setLight(false) -> LED söner
RPC_Response setLight(const RPC_Data &veri) {
  isikAcik = veri.as<bool>();
  if (isikAcik) led.turnOn(); else led.turnOff();
  Serial.println(isikAcik ? "Otomasyon: LED yandı" : "Otomasyon: LED söndü");
  tb.sendAttributeData("light", isikAcik);  // LED'in durumunu platforma bildir
  return RPC_Response("light", isikAcik);
}

const std::array<RPC_Callback, 1U> komutlar = {
  RPC_Callback{ "setLight", setLight }
};

void wifiyeBaglan() {
  Serial.print("Wi-Fi'ye bağlanılıyor");
  WiFi.begin(WIFI_ADI, WIFI_SIFRE);
  while (WiFi.status() != WL_CONNECTED) {
    delay(500);
    Serial.print(".");
  }
  Serial.println(" bağlandı!");
}

bool sunucuyaBaglan() {
  Serial.println("iot.pinoo.io'ya bağlanılıyor...");
  if (!tb.connect(SUNUCU, TOKEN, PORT)) {
    Serial.println("Bağlanamadı. TOKEN'ı kontrol et.");
    return false;
  }
  tb.RPC_Subscribe(komutlar.cbegin(), komutlar.cend());  // otomasyondan gelen komutları dinle
  tb.sendAttributeData("light", isikAcik);
  Serial.println("iot.pinoo.io'ya bağlandı!");
  return true;
}

void setup() {
  Serial.begin(115200);
  dht.begin();
  led.begin();
  wifiyeBaglan();
}

void loop() {
  // Bağlantı koptuysa yeniden bağlan
  if (WiFi.status() != WL_CONNECTED) {
    wifiyeBaglan();
    return;
  }
  if (!tb.connected() && !sunucuyaBaglan()) {
    delay(3000);
    return;
  }
  tb.loop();

  // 5 saniyede bir sıcaklık ve nemi gönder
  if (millis() - sonOlcum >= 5000) {
    sonOlcum = millis();
    if (dht.read()) {
      float sicaklik = dht.getTemperature();
      float nem = dht.getHumidity();
      tb.sendTelemetryData("temperature", sicaklik);
      tb.sendTelemetryData("humidity", nem);
      Serial.print("Sıcaklık: ");
      Serial.print(sicaklik);
      Serial.print(" °C   Nem: %");
      Serial.println(nem);
    } else {
      Serial.println("Sensör okunamadı, kabloyu kontrol et.");
    }
  }

  delay(20);
}

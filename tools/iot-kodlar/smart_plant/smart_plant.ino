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
Pinoo_TempHumidity dht(DOOR2);  // Sıcaklık-nem sensörü Kapı 2'de
Pinoo_Led  role(DOOR3);         // Röle Kapı 3'te (röle de LED gibi açılıp kapanır)
Pinoo_Ldr  isikSensoru(DOOR5);  // Işık sensörü Kapı 5'te

WiFiClient wifiIstemcisi;
Arduino_MQTT_Client mqttIstemcisi(wifiIstemcisi);
ThingsBoard tb(mqttIstemcisi);

unsigned long sonGonderim = 0;

// Panodaki "Röle" düğmesi bu fonksiyonu çağırır
RPC_Response roleKontrol(const RPC_Data &veri) {
  bool ac = veri.as<bool>();
  if (ac) role.turnOn(); else role.turnOff();
  Serial.println(ac ? "Röle açıldı" : "Röle kapandı");
  return RPC_Response("status", ac);
}

const std::array<RPC_Callback, 1U> komutlar = {
  RPC_Callback{ "roleKontrol", roleKontrol }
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
  tb.RPC_Subscribe(komutlar.cbegin(), komutlar.cend());  // panodan gelen komutları dinle
  Serial.println("iot.pinoo.io'ya bağlandı!");
  return true;
}

void setup() {
  Serial.begin(115200);
  dht.begin();
  role.begin();
  isikSensoru.begin();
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

  // Sensörleri 2 saniyede bir ölç ve gönder
  if (millis() - sonGonderim >= 2000) {
    sonGonderim = millis();

    int isikSiddeti = isikSensoru.readValue();  // 0-1023 arası ham değer
    tb.sendTelemetryData("isikSiddeti", isikSiddeti);
    Serial.print("Işık: ");
    Serial.print(isikSiddeti);

    if (dht.read()) {
      float sicaklik = dht.getTemperature();
      float nem = dht.getHumidity();
      tb.sendTelemetryData("sicaklik", sicaklik);
      tb.sendTelemetryData("nem", nem);
      Serial.print("   Sıcaklık: ");
      Serial.print(sicaklik);
      Serial.print(" °C   Nem: %");
      Serial.print(nem);
    }
    Serial.println();
  }

  delay(50);
}

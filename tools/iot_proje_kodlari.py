# Tek sensörlü IoT proje sayfalarının (esp32/iot-projects) adım ve kod bölümünü
# Pinoo SDK ile yazılmış ortak bir şablondan üretir.
#
# Kullanım:
#   python tools/iot_proje_kodlari.py            -> sayfaları günceller
#   python tools/iot_proje_kodlari.py --sketch D -> her kodu D/<sayfa>/<sayfa>.ino olarak yazar (derleme testi için)
#
# Sayfada "**1. Adım" ile başlayan satırdan ana kod bloğunun sonuna kadar olan kısım değişir;
# panoyla (dashboard) ilgili sonraki adımlara dokunulmaz.
import os, re, sys

KOK = os.path.join(os.path.dirname(__file__), "..", "docs", "tr", "esp32", "iot-projects")

SABLON = """\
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
const unsigned long GONDERME_ARALIGI = {aralik};  // milisaniye

{nesneler}

WiFiClient wifiIstemcisi;
Arduino_MQTT_Client mqttIstemcisi(wifiIstemcisi);
ThingsBoard tb(mqttIstemcisi);

unsigned long sonGonderim = 0;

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
  Serial.println("iot.pinoo.io'ya bağlandı!");
  return true;
}

void setup() {
  Serial.begin(115200);
{baslat}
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

{dongu}
}
"""

# Belirli aralıkla ölçüp gönderen döngü gövdesi
ARALIKLI = """\
  // Her {saniye} saniyede bir ölç ve gönder
  if (millis() - sonGonderim < GONDERME_ARALIGI) return;
  sonGonderim = millis();

{olcum}"""

SAYFALAR = {
  "light-sensor-iot": dict(
    modul="Işık şiddeti sensörünü (LDR)", kapi=5, kapilar="Kapı 5, 8 ya da 9",
    nesneler="Pinoo_Ldr isikSensoru(DOOR5);   // Işık sensörü Kapı 5'te",
    baslat="  isikSensoru.begin();",
    olcum="""\
  int isikSiddeti = isikSensoru.getLightPercentage();  // 0-100 arası
  Serial.print("Işık şiddeti: %");
  Serial.println(isikSiddeti);
  tb.sendTelemetryData("isikSiddeti", isikSiddeti);""",
    anahtar=["isikSiddeti"],
  ),
  "soil-moisture-iot": dict(
    modul="Toprak nem sensörünü", kapi=9, kapilar="Kapı 5, 8 ya da 9",
    nesneler="Pinoo_SoilMoisture nemSensoru(DOOR9);   // Toprak nem sensörü Kapı 9'da",
    baslat="  nemSensoru.begin();",
    olcum="""\
  int toprakNem = nemSensoru.getMoisturePercentage();  // 0 = kuru, 100 = çok ıslak
  Serial.print("Toprak nemi: %");
  Serial.println(toprakNem);
  tb.sendTelemetryData("toprakNem", toprakNem);""",
    anahtar=["toprakNem"],
  ),
  "water-level-iot": dict(
    modul="Su seviye sensörünü", kapi=8, kapilar="Kapı 5, 8 ya da 9",
    nesneler="Pinoo_WaterSensor suSensoru(DOOR8);   // Su seviye sensörü Kapı 8'de",
    baslat="  suSensoru.begin();",
    olcum="""\
  int suSeviyesi = map(suSensoru.readValue(), 0, 1023, 0, 100);  // yüzdeye çevir
  Serial.print("Su seviyesi: %");
  Serial.println(suSeviyesi);
  tb.sendTelemetryData("suSeviyesi", suSeviyesi);""",
    anahtar=["suSeviyesi"],
  ),
  "temperature-humidity-iot": dict(
    modul="Sıcaklık ve nem sensörünü", kapi=1, kapilar="Kapı 1, 2, 3, 4, 6, 7 ya da 8",
    nesneler="Pinoo_TempHumidity dht(DOOR1);   // Sıcaklık-nem sensörü Kapı 1'de",
    baslat="  dht.begin();",
    olcum="""\
  if (!dht.read()) {
    Serial.println("Sensör okunamadı, kabloyu kontrol et.");
    return;
  }
  float sicaklik = dht.getTemperature();
  float nem = dht.getHumidity();
  Serial.print("Sıcaklık: ");
  Serial.print(sicaklik);
  Serial.print(" °C   Nem: %");
  Serial.println(nem);
  tb.sendTelemetryData("sicaklik", sicaklik);
  tb.sendTelemetryData("nem", nem);""",
    anahtar=["sicaklik", "nem"],
  ),
  "distance-sensor-iot": dict(
    modul="Ultrasonik mesafe sensörünü", kapi=3, kapilar="Kapı 3, 4, 6, 7 ya da 8",
    nesneler="Pinoo_DistanceSensor mesafeSensoru(DOOR3);   // Mesafe sensörü Kapı 3'te",
    baslat="  mesafeSensoru.begin();",
    aralik=1000,
    olcum="""\
  float mesafe = mesafeSensoru.getDistance();  // santimetre
  if (mesafe < 0) {
    Serial.println("Ölçüm yok: önünde cisim yok ya da çok uzakta.");
    return;
  }
  Serial.print("Mesafe: ");
  Serial.print(mesafe);
  Serial.println(" cm");
  tb.sendTelemetryData("mesafe", mesafe);""",
    anahtar=["mesafe"],
  ),
  "button-iot": dict(
    modul="Buton modülünü", kapi=2, kapilar="Kapı 1-9 arasındaki herhangi biri",
    nesneler="Pinoo_Button buton(DOOR2);   // Buton Kapı 2'de\n\nint oncekiDurum = -1;  // butonun son gönderilen durumu",
    baslat="  buton.begin();",
    dongu="""\
  // Butonun durumu değişince hemen gönder
  int butonStat = buton.isPressed() ? 1 : 0;  // 1 = basılı, 0 = basılı değil
  if (butonStat != oncekiDurum) {
    oncekiDurum = butonStat;
    Serial.print("Buton: ");
    Serial.println(butonStat);
    tb.sendTelemetryData("butonStat", butonStat);
  }
  delay(20);""",
    anahtar=["butonStat"],
    aciklama="Buton durumu her değiştiğinde (basınca 1, bırakınca 0) iot.pinoo.io'ya gönderilir.",
  ),
}


HUGE_APP = """!!! warning "Yüklemeden önce: Huge APP"
    Wi-Fi ve iot.pinoo.io kütüphaneleri büyük olduğu için kod varsayılan alana zor sığar. Arduino IDE'de **Araçlar > Partition Scheme** menüsünden **Huge APP (3MB No OTA/1MB SPIFFS)** seçeneğini seç. Seçmezsen "Sketch too big" hatası alabilirsin."""


def kod(ad, s):
    aralik = s.get("aralik", 2000)
    dongu = s.get("dongu") or ARALIKLI.format(saniye=aralik // 1000, olcum=s["olcum"])
    metin = (SABLON.replace("{aralik}", str(aralik)).replace("{nesneler}", s["nesneler"])
             .replace("{baslat}", s["baslat"]).replace("{dongu}", dongu))
    if s.get("dongu"):  # aralıklı göndermeyen kodda bu iki satır kullanılmaz
        metin = metin.replace("const unsigned long GONDERME_ARALIGI = " + str(aralik) + ";  // milisaniye\n", "")
        metin = metin.replace("unsigned long sonGonderim = 0;\n\n", "")
    return metin


def bolum(ad, s):
    anahtarlar = " ve ".join(f"`{a}`" for a in s["anahtar"])
    if len(s["anahtar"]) > 1:
        veri_adi = f"Gönderilen veri adları (data key) {anahtarlar}. Panoda bu adları kullanacağız."
    else:
        veri_adi = f"Gönderilen veri adı (data key) {anahtarlar}. Panoda bu adı kullanacağız."
    aciklama = s.get("aciklama") or f"Kart ölçtüğü değeri {s.get('aralik', 2000) // 1000} saniyede bir iot.pinoo.io'ya gönderir."
    return f"""**1. Adım: Modülü Bağlama**

{s['modul']} Pinoo ESP32'nin **Kapı {s['kapi']}**'{ek(s['kapi'])} bağlayalım. Başka bir kapı da kullanabilirsin: {s['kapilar']}. O zaman koddaki `DOOR{s['kapi']}` ifadesini de değiştir.

!!! info "Pinoo SDK gerekli"
    Kod Pinoo SDK'yı kullanır. Kurulu değilse [Arduino IDE kurulumu](../quick-start/install.md) sayfasındaki adımları izle.

**2. Adım: Kodu Yükleme**

Aşağıdaki kodu Arduino IDE'ye yapıştıralım. En üstteki üç satıra Wi-Fi adını, Wi-Fi şifreni ve iot.pinoo.io'daki cihazının **TOKEN**'ını yazalım. Sonra kodu karta yükleyelim.

{HUGE_APP}

{aciklama} {veri_adi}

```arduino
{kod(ad, s)}```

Seri Port Ekranı'nı **115200** baud hızında açarsan bağlantı adımlarını ve gönderilen değerleri görebilirsin.

**3. Adım: Değeri Panoda Gösterme**
"""


def ek(n):
    # Kapı 1'e, 2'ye, 3'e, 4'e, 5'e, 6'ya, 7'ye, 8'e, 9'a
    return {1: "e", 2: "ye", 3: "e", 4: "e", 5: "e", 6: "ya", 7: "ye", 8: "e", 9: "a"}[n]


if "--sketch" in sys.argv:
    hedef = sys.argv[sys.argv.index("--sketch") + 1]
    for ad, s in SAYFALAR.items():
        k = os.path.join(hedef, ad.replace("-", "_"))
        os.makedirs(k, exist_ok=True)
        open(os.path.join(k, ad.replace("-", "_") + ".ino"), "w", encoding="utf-8").write(kod(ad, s))
    sys.exit(0)

for ad, s in SAYFALAR.items():
    yol = os.path.join(KOK, ad + ".md")
    metin = open(yol, encoding="utf-8").read()
    bas = re.search(r"^.*1\\?\.\s+Adım.*$", metin, re.M)
    # ana kod bloğu: başlangıçtan sonraki en uzun arduino bloğu
    bloklar = list(re.finditer(r"^```arduino\n.*?^```\n", metin[bas.start():], re.M | re.S))
    ana = max(bloklar, key=lambda m: len(m.group(0)))
    bit = bas.start() + ana.end()
    # önceki çalıştırmalardan kalan kuyruk (Seri Port paragrafı + 3. Adım satırı) tekrarlanmasın
    kuyruk = re.compile(r"\nSeri Port Ekranı'nı \*\*115200\*\*[^\n]*\n\n\*\*3\. Adım: Değeri Panoda Gösterme\*\*\n")
    while True:
        m = kuyruk.match(metin, bit)
        if not m:
            break
        bit = m.end()
    yeni = metin[:bas.start()] + bolum(ad, s) + metin[bit:]
    open(yol, "w", encoding="utf-8", newline="\n").write(yeni)
    print("güncellendi:", ad)

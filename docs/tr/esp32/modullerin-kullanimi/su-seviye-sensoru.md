# Su Seviye Sensörü Nedir? Nasıl Kullanılır?

Su Seviye Sensörü (Water Level Sensor), üzerinde yer alan paralel bakır hatlar sayesinde suya temas ettiğinde oluşan direnç değişimini ölçen analog bir giriş sensörüdür. Yağmur alarmı projelerinde, su deposu doluluk kontrollerinde veya akıllı tarım sulama sistemlerinde suyun yüksekliğini tespit etmek için kullanılır.

!!! info "Bilgi"

    **Takılabileceği kapılar:** Kapı 5, 6, 7, 8, 9 (analog). Kapıların haritasını [Pinoo ESP32 Kart Şeması](../nedir/pinoo-esp32-kart-semasi.md) sayfasında görebilirsin.

![Su Seviye Sensörü, Pinoo modül tablosunda öne çıkarılmış](../assets/modul-su-seviye-sensoru.jpg)

***

## 1. Bağlantı ve Pin Yapısı

Bu modül Pinoo ESP32 üzerinde uygun özelliklere sahip bir kapıya (door) bağlanmalıdır.

| Kart Modeli | Kullanılabilecek Kapılar (Doors) |
| --- | --- |
| **Pinoo ESP32** | Kapı 5, 6, 7, 8, 9 |

!!! warning "Dikkat"

    Wi-Fi açıkken **Kapı 6 ve Kapı 7**'den analog okuma yapılamaz (bu kapılar Wi-Fi'nin de kullandığı ADC2'ye bağlıdır). İnternete bağlı projelerde bu modülü **Kapı 5, 8 ya da 9**'a tak.

### Bağlantı Diyagramı

```mermaid
graph LR
    PinooCard["Pinoo ESP32 Kartı"] -->|"Analog kapı (5, 6, 7, 8, 9)"| RJ11_Kablo["RJ11 Bağlantı Kablosu"]
    RJ11_Kablo --> Modul["Su Seviye Sensörü"]
```

***

## 2. Pinoo SDK ile Kullanım (Arduino C++)

Aşağıdaki kod, bu modülün **Pinoo SDK** kullanılarak hazırlanmış örneğidir. Örnekte modül **Kapı 8**'e bağlanmıştır. Arduino IDE'de **Dosya > Örnekler > Pinoo Modules > Pinoo\_ESP32 > WaterSensor** yolundan da açabilirsin.

```cpp
/**
 * @file WaterSensor.ino
 * @brief Pinoo ESP32 Shield — Su Seviyesi Sensörü kullanım örneği.
 *
 * Bu örnek Port 8'e bağlı Su Seviyesi sensöründen su seviyesi miktarını (%)
 * analog olarak okumayı gösterir.
 *
 * UYARI: Port 8 (D32/D33) analog okumayı (ADC) destekler. ESP32 12-bit ADC
 * değeri SDK tarafından otomatik olarak 10-bit (0-1023) aralığına ölçeklenir.
 *
 * Bilingual (TR/EN) Water Level Sensor example for Pinoo ESP32 Shield.
 */

#include <Pinoo.h>

#if !defined(ARDUINO_ARCH_ESP32)
  #error "Bu ornek yalnizca Pinoo ESP32 Shield icin gecerlidir. / This example is only for Pinoo ESP32 Shield."
#endif

// Port 8 üzerinde Su Seviyesi Sensörü / Water Level Sensor on Port 8 (D32)
Pinoo_WaterSensor suSensoru(DOOR8);

void setup() {
  Serial.begin(115200);
  suSensoru.begin(); // Sensörü başlat / Initialize sensor
}

void loop() {
  // Ham analog seviyeyi ve yüzde miktarını oku
  // Read raw analog value and level percentage
  int hamDeger = suSensoru.readValue();
  int yuzde = map(hamDeger, 0, 1023, 0, 100);

  Serial.print("Ham Deger / Raw: ");
  Serial.print(hamDeger);
  Serial.print(" | Su Seviyesi / Water Level: ");
  Serial.print(yuzde);
  Serial.println("%");

  delay(300);
}
```

### Ne göreceksin?

Seri monitörde (115200 baud) ham değer ve su seviyesi (yüzde) yazar. Sensörü suya daldırdıkça değer değişir.

***

## 3. Kullanılan Fonksiyonlar

| Fonksiyon | Ne yapar? |
| --- | --- |
| `begin()` | Sensör pinini hazırlar. |
| `readValue()` | Ham analog değeri verir. Sensörün suya daldırılan kısmı büyüdükçe değer değişir. |

***

## 4. Sık Yapılan Hatalar

| Belirti | Olası neden | Çözüm |
| --- | --- | --- |
| Derleme hatası `E01` | Modül analog olmayan bir kapıya tanımlandı | `DOOR5`, `DOOR8` ya da `DOOR9` kullan |
| Modül çalışmıyor | Kablo yanlış kapıya takılı ya da koddaki kapı farklı | Kabloyu ve koddaki `DOORn` ifadesini karşılaştır |

***

## Sonraki Adım

Diğer modülleri keşfetmek için [Modüllerin Kullanımı](led-modulu.md) bölümüne, hangi modülün hangi kapıya takıldığını görmek için [Kart Şeması](../nedir/pinoo-esp32-kart-semasi.md) sayfasına bak.

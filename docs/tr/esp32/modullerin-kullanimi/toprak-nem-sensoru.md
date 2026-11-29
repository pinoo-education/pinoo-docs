# Toprak & Nem Sensörü Nedir? Nasıl Kullanılır?

Toprak Nem Sensörü (Soil Moisture Sensor), toprak içerisindeki su miktarını (nem seviyesini) ölçmek amacıyla kullanılan analog bir giriş sensörüdür. Sensörün iki probu toprakta bulunan suyun direncini ölçer. Akıllı sulama sistemlerinde, çiçek saksısı takip projelerinde ve tarım otomasyonlarında yaygın olarak tercih edilir.

!!! info "Bilgi"

    **Takılabileceği kapılar:** Kapı 5, 6, 7, 8, 9 (analog). Kapıların haritasını [Pinoo ESP32 Kart Şeması](../nedir/pinoo-esp32-kart-semasi.md) sayfasında görebilirsin.

![Toprak & Nem Sensörü, Pinoo modül tablosunda öne çıkarılmış](../assets/modul-toprak-nem-sensoru.jpg)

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
    RJ11_Kablo --> Modul["Toprak & Nem Sensörü"]
```

***

## 2. Pinoo SDK ile Kullanım (Arduino C++)

Aşağıdaki kod, bu modülün **Pinoo SDK** kullanılarak hazırlanmış örneğidir. Örnekte modül **Kapı 9**'a bağlanmıştır. Arduino IDE'de **Dosya > Örnekler > Pinoo Modules > Pinoo\_ESP32 > SoilMoisture** yolundan da açabilirsin.

```cpp
/**
 * @file SoilMoisture.ino
 * @brief Pinoo ESP32 Shield — Toprak Nem Sensörü kullanım örneği.
 *
 * Bu örnek Port 9'a bağlı Toprak Nem (Soil Moisture) sensöründen 
 * toprağın nem oranını (%) okumayı gösterir.
 *
 * UYARI: Port 9 (D34) input-only analog bir pindir ve yalnızca sensör okumaları için
 * kullanılabilir. ESP32'nin 12-bit ADC değeri otomatik olarak 10-bit (0-1023)
 * aralığına ölçeklenir.
 *
 * Bilingual (TR/EN) Soil Moisture Sensor example for Pinoo ESP32 Shield.
 */

#include <Pinoo.h>

#if !defined(ARDUINO_ARCH_ESP32)
  #error "Bu ornek yalnizca Pinoo ESP32 Shield icin gecerlidir. / This example is only for Pinoo ESP32 Shield."
#endif

// Port 9 üzerinde Toprak Nem Sensörü / Soil Moisture on Port 9 (D34, input-only analog)
Pinoo_SoilMoisture nemSensoru(DOOR9);

void setup() {
  Serial.begin(115200);
  nemSensoru.begin(); // Sensörü başlat / Initialize sensor
}

void loop() {
  // Ham direnç değerini ve nem yüzdesini (%0-100) oku
  // Read raw analog value and humidity percentage (0-100%)
  int hamDeger = nemSensoru.readValue();
  int yuzde = nemSensoru.getMoisturePercentage();

  Serial.print("Ham Deger / Raw: ");
  Serial.print(hamDeger);
  Serial.print(" | Toprak Nem / Soil Moisture: ");
  Serial.print(yuzde);
  Serial.println("%");

  delay(500);
}
```

### Ne göreceksin?

Seri monitörde (115200 baud) ham değer ve toprak nemi (yüzde) yazar. Probu ıslak toprağa batırınca değer değişir.

***

## 3. Kullanılan Fonksiyonlar

| Fonksiyon | Ne yapar? |
| --- | --- |
| `begin()` | Sensör pinini hazırlar. |
| `readValue()` | Ham analog değeri verir. |
| `getMoisturePercentage()` | Nemi yüzde (%) olarak verir. |

***

## 4. Sık Yapılan Hatalar

| Belirti | Olası neden | Çözüm |
| --- | --- | --- |
| Derleme hatası `E01` | Modül analog olmayan bir kapıya tanımlandı | `DOOR5`, `DOOR8` ya da `DOOR9` kullan |
| Modül çalışmıyor | Kablo yanlış kapıya takılı ya da koddaki kapı farklı | Kabloyu ve koddaki `DOORn` ifadesini karşılaştır |

***

## Sonraki Adım

Diğer modülleri keşfetmek için [Modüllerin Kullanımı](led-modulu.md) bölümüne, hangi modülün hangi kapıya takıldığını görmek için [Kart Şeması](../nedir/pinoo-esp32-kart-semasi.md) sayfasına bak.

# Potansiyometre Nedir? Nasıl Kullanılır?

Potansiyometre modülü, dışarıdan fiziksel olarak döndürülerek direnç değeri değiştirilebilen ayarlı bir dirençtir. Karta gelen voltajı değiştirerek çalışır ve analog bir giriş elemanıdır. Robot kolların eklem hareketlerinde, radyo benzeri ses/parlaklık kısma/açma ayarlarında ve çeşitli oyunlarda kontrol elemanı olarak yaygın biçimde kullanılır.

!!! info "Bilgi"

    **Takılabileceği kapılar:** Kapı 5, 6, 7, 8, 9 (analog). Kapıların haritasını [Pinoo ESP32 Kart Şeması](../nedir/pinoo-esp32-kart-semasi.md) sayfasında görebilirsin.

![Potansiyometre, Pinoo modül tablosunda öne çıkarılmış](../assets/modul-potansiyometre.jpg)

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
    RJ11_Kablo --> Modul["Potansiyometre"]
```

***

## 2. Pinoo SDK ile Kullanım (Arduino C++)

Aşağıdaki kod, bu modülün **Pinoo SDK** kullanılarak hazırlanmış örneğidir. Örnekte modül **Kapı 5**'e bağlanmıştır. Arduino IDE'de **Dosya > Örnekler > Pinoo Modules > Pinoo\_ESP32 > Potentiometer** yolundan da açabilirsin.

```cpp
/**
 * @file Potentiometer.ino
 * @brief Pinoo ESP32 Shield — Potansiyometre modülü kullanım örneği.
 *
 * Bu örnek Port 5'e bağlı olan Potansiyometre modülünün analog değerini
 * okumayı gösterir.
 *
 * UYARI: Port 5 (D36) input-only analog pindir. Donanımsal 12-bit ADC çözünürlüğü,
 * SDK tarafından otomatik olarak 10-bit (0-1023) aralığına ölçeklenir.
 *
 * Bilingual (TR/EN) Potentiometer example for Pinoo ESP32 Shield.
 */

#include <Pinoo.h>

#if !defined(ARDUINO_ARCH_ESP32)
  #error "Bu ornek yalnizca Pinoo ESP32 Shield icin gecerlidir. / This example is only for Pinoo ESP32 Shield."
#endif

// Port 5 üzerinde Potansiyometre / Potentiometer on Port 5 (D36, input-only analog)
Pinoo_Potentiometer pot(DOOR5);

void setup() {
  Serial.begin(115200);
  pot.begin(); // Potansiyometreyi başlat / Initialize potentiometer
}

void loop() {
  // Ham analog değeri ve direnç yüzdesini (%0-100) oku
  // Read raw analog value and position percentage (0-100%)
  int hamDeger = pot.readValue();
  int yuzde = pot.getValuePercentage();

  Serial.print("Ham Deger / Raw: ");
  Serial.print(hamDeger);
  Serial.print(" | Pozisyon / Position %: ");
  Serial.print(yuzde);
  Serial.println("%");

  delay(200);
}
```

### Ne göreceksin?

Seri monitörde (115200 baud) ham değer ve düğmenin konumu (yüzde) yazar. Düğmeyi çevirdikçe değer değişir.

***

## 3. Kullanılan Fonksiyonlar

| Fonksiyon | Ne yapar? |
| --- | --- |
| `begin()` | Pot pinini hazırlar. |
| `readValue()` | Ham analog değeri verir. |
| `getValuePercentage()` | Düğmenin konumunu yüzde (%) olarak verir. |

***

## 4. Sık Yapılan Hatalar

| Belirti | Olası neden | Çözüm |
| --- | --- | --- |
| Derleme hatası `E01` | Modül analog olmayan bir kapıya tanımlandı | `DOOR5`, `DOOR8` ya da `DOOR9` kullan |
| Modül çalışmıyor | Kablo yanlış kapıya takılı ya da koddaki kapı farklı | Kabloyu ve koddaki `DOORn` ifadesini karşılaştır |

***

## Sonraki Adım

Diğer modülleri keşfetmek için [Modüllerin Kullanımı](led-modulu.md) bölümüne, hangi modülün hangi kapıya takıldığını görmek için [Kart Şeması](../nedir/pinoo-esp32-kart-semasi.md) sayfasına bak.

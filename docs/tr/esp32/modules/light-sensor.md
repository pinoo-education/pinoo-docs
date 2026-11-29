---
icon: material/brightness-6
---

# Işık Şiddeti Sensörü Nedir? Nasıl Kullanılır?

Işık Şiddeti Sensörü (LDR - Light Dependent Resistor), üzerine düşen ışık miktarına (lüks değerine) bağlı olarak direnç değeri değişen ve bu sayede ortamın aydınlık veya karanlık olduğunu algılayan analog bir giriş sensörüdür. Akıllı sokak lambası projelerinde, gece-gündüz algılayıcı devrelerde veya ışık takip eden güneş paneli sistemlerinde sıkça tercih edilir.

!!! info "Bilgi"

    **Takılabileceği kapılar:** Kapı 5, 6, 7, 8, 9 (analog). Kapıların haritasını [Pinoo ESP32 Kart Şeması](../basics/board-map.md) sayfasında görebilirsin.

![Işık Şiddeti Sensörü, Pinoo modül tablosunda öne çıkarılmış](../assets/modul-isik-siddeti-sensoru.jpg)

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
    RJ11_Kablo --> Modul["Işık Şiddeti Sensörü"]
```

***

## 2. Pinoo SDK ile Kullanım (Arduino C++)

Aşağıdaki kod, bu modülün **Pinoo SDK** kullanılarak hazırlanmış örneğidir. Örnekte modül **Kapı 5**'e bağlanmıştır. Arduino IDE'de **Dosya > Örnekler > Pinoo Modules > Pinoo\_ESP32 > Ldr** yolundan da açabilirsin.

```cpp
/**
 * @file Ldr.ino
 * @brief Pinoo ESP32 Shield — LDR (Işık) Sensörü kullanım örneği.
 *
 * Bu örnek Port 5'e bağlı LDR modülünden ortamın ışık yoğunluğunu okumayı gösterir.
 *
 * UYARI: Port 5 (D36) input-only analog bir pindir ve yalnızca sensör okumaları için
 * kullanılabilir. ESP32'nin 12-bit ADC değeri otomatik olarak 10-bit (0-1023)
 * aralığına ölçeklenir.
 *
 * Bilingual (TR/EN) LDR (Light Sensor) example for Pinoo ESP32 Shield.
 */

#include <Pinoo.h>

#if !defined(ARDUINO_ARCH_ESP32)
  #error "Bu ornek yalnizca Pinoo ESP32 Shield icin gecerlidir. / This example is only for Pinoo ESP32 Shield."
#endif

// Port 5 üzerinde LDR sensörü / LDR sensor on Port 5 (D36, input-only analog)
Pinoo_Ldr ldr(DOOR5);

void setup() {
  Serial.begin(115200);
  ldr.begin(); // Sensörü başlat / Initialize LDR
}

void loop() {
  // Ham analog değeri ve ışık yüzdesini (%0-100) oku
  // Read raw value and percentage (0-100%)
  int hamDeger = ldr.readValue();
  int yuzde = ldr.getLightPercentage();

  Serial.print("Ham Deger / Raw Value: ");
  Serial.print(hamDeger);
  Serial.print(" | Isik Yuzdesi / Light %: ");
  Serial.print(yuzde);
  Serial.println("%");

  delay(300);
}
```

### Ne göreceksin?

Seri monitörde (115200 baud) ham değer ve ışık yüzdesi yazar. Sensörü elinle kapatınca değer değişir.

***

## 3. Kullanılan Fonksiyonlar

| Fonksiyon | Ne yapar? |
| --- | --- |
| `begin()` | Sensör pinini hazırlar. |
| `readValue()` | Ham analog değeri verir. |
| `getLightPercentage()` | Işık seviyesini yüzde (%) olarak verir. |

***

## 4. Sık Yapılan Hatalar

| Belirti | Olası neden | Çözüm |
| --- | --- | --- |
| Derleme hatası `E01` | Modül analog olmayan bir kapıya tanımlandı | `DOOR5`, `DOOR8` ya da `DOOR9` kullan |
| Modül çalışmıyor | Kablo yanlış kapıya takılı ya da koddaki kapı farklı | Kabloyu ve koddaki `DOORn` ifadesini karşılaştır |

***

## Sonraki Adım

Diğer modülleri keşfetmek için [Modüllerin Kullanımı](led.md) bölümüne, hangi modülün hangi kapıya takıldığını görmek için [Kart Şeması](../basics/board-map.md) sayfasına bak.


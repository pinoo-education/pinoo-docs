---
icon: material/motion-sensor
---

# Hareket Sensörü Nedir? Nasıl Kullanılır?

Hareket Sensörü (PIR - Pasif Kızılötesi Sensör), görüş alanındaki canlıların yaydığı kızılötesi dalgaları (ısı değişimlerini) algılayarak ortamda hareket olup olmadığını tespit eden dijital bir giriş sensörüdür. Akıllı ev ışıklandırmalarında, otomatik kapı sistemlerinde veya güvenlik alarm projelerinde sıkça tercih edilir.

!!! info "Bilgi"

    **Takılabileceği kapılar:** Kapı 1, 2, 3, 4, 6, 7, 8 (dijital). Kapıların haritasını [Pinoo ESP32 Kart Şeması](../basics/board-map.md) sayfasında görebilirsin.

![Hareket Sensörü, Pinoo modül tablosunda öne çıkarılmış](../assets/modul-hareket-sensoru.jpg)

***

## 1. Bağlantı ve Pin Yapısı

Bu modül Pinoo ESP32 üzerinde uygun özelliklere sahip bir kapıya (door) bağlanmalıdır.

| Kart Modeli | Kullanılabilecek Kapılar (Doors) |
| --- | --- |
| **Pinoo ESP32** | Kapı 1, 2, 3, 4, 6, 7, 8 |

!!! warning "Dikkat"

    Kapı 5 ve Kapı 9 yalnızca okuma yapan analog kapılardır, Kapı 10 ise I2C hattıdır. Bu modül o kapılara takılmaz.

### Bağlantı Diyagramı

```mermaid
graph LR
    PinooCard["Pinoo ESP32 Kartı"] -->|"Dijital kapı (1-4 ya da 6-8)"| RJ11_Kablo["RJ11 Bağlantı Kablosu"]
    RJ11_Kablo --> Modul["Hareket Sensörü"]
```

***

## 2. Pinoo SDK ile Kullanım (Arduino C++)

Aşağıdaki kod, bu modülün **Pinoo SDK** kullanılarak hazırlanmış örneğidir. Örnekte modül **Kapı 1**'e bağlanmıştır. Arduino IDE'de **Dosya > Örnekler > Pinoo Modules > Pinoo\_ESP32 > Pir** yolundan da açabilirsin.

```cpp
/**
 * @file Pir.ino
 * @brief Pinoo ESP32 Shield — PIR Hareket Sensörü kullanım örneği.
 *
 * Bu örnek Port 1'e bağlı PIR Hareket Sensöründen gelen dijital sinyali
 * okuyarak ortamda bir hareket olup olmadığını algılamayı gösterir.
 *
 * Bilingual (TR/EN) PIR Motion Sensor example for Pinoo ESP32 Shield.
 */

#include <Pinoo.h>

#if !defined(ARDUINO_ARCH_ESP32)
  #error "Bu ornek yalnizca Pinoo ESP32 Shield icin gecerlidir. / This example is only for Pinoo ESP32 Shield."
#endif

// Port 1 üzerinde PIR Hareket Sensörü / PIR Sensor on Port 1 (D16)
Pinoo_Pir pir(DOOR1);

void setup() {
  Serial.begin(115200);
  pir.begin(); // Sensörü başlat / Initialize PIR sensor
}

void loop() {
  // Hareket algılandı mı kontrol et / Check if motion detected
  bool hareketVar = pir.isMotionDetected();

  if (hareketVar) {
    Serial.println("HAREKET ALGILANDI! / MOTION DETECTED!");
  } else {
    Serial.println("Hareket yok. / No motion.");
  }

  delay(250);
}
```

### Ne göreceksin?

Seri monitörde (115200 baud) hareket algılanınca `HAREKET ALGILANDI! / MOTION DETECTED!`, algılanmayınca `Hareket yok. / No motion.` yazar.

***

## 3. Kullanılan Fonksiyonlar

| Fonksiyon | Ne yapar? |
| --- | --- |
| `begin()` | Sensör pinini hazırlar. |
| `isMotionDetected()` | Hareket algılanırsa `true` döner. |
| `readValue()` | Sensörün ham değerini verir (`1` hareket var, `0` yok). |

***

## 4. Sık Yapılan Hatalar

| Belirti | Olası neden | Çözüm |
| --- | --- | --- |
| Derleme hatası `E13` | Modül dijital olmayan bir kapıya tanımlandı (Kapı 5, 9 ya da 10) | `DOOR1`, `DOOR2`, `DOOR3`, `DOOR4`, `DOOR6`, `DOOR7` ya da `DOOR8` kullan |
| Modül çalışmıyor | Kablo yanlış kapıya takılı ya da koddaki kapı farklı | Kabloyu ve koddaki `DOORn` ifadesini karşılaştır |

***

## Sonraki Adım

Diğer modülleri keşfetmek için [Modüllerin Kullanımı](led.md) bölümüne, hangi modülün hangi kapıya takıldığını görmek için [Kart Şeması](../basics/board-map.md) sayfasına bak.


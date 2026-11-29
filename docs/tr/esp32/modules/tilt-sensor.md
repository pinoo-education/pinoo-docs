---
icon: material/angle-acute
---

# Eğim & Darbe Sensörü Nedir? Nasıl Kullanılır?

Eğim ve Darbe Sensörü (Tilt & Vibration Sensor), içinde yer alan küçük metal bilyeler sayesinde sensörün eğim açısı değiştiğinde veya sarsıntı/darbe aldığında durumu algılayan dijital bir giriş modülüdür. Deprem algılayıcı projelerinde, hırsızlık alarmı sistemlerinde veya oyuncaklardaki devrilme tespitlerinde sıkça tercih edilir.

!!! info "Bilgi"

    **Takılabileceği kapılar:** Kapı 1, 2, 3, 4, 6, 7, 8 (dijital). Kapıların haritasını [Pinoo ESP32 Kart Şeması](../basics/board-map.md) sayfasında görebilirsin.

![Eğim & Darbe Sensörü, Pinoo modül tablosunda öne çıkarılmış](../assets/modul-egim-darbe-sensoru.jpg)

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
    RJ11_Kablo --> Modul["Eğim & Darbe Sensörü"]
```

***

## 2. Pinoo SDK ile Kullanım (Arduino C++)

Aşağıdaki kod, bu modülün **Pinoo SDK** kullanılarak hazırlanmış örneğidir. Örnekte modül **Kapı 2**'ye bağlanmıştır. Arduino IDE'de **Dosya > Örnekler > Pinoo Modules > Pinoo\_ESP32 > Tilt** yolundan da açabilirsin.

```cpp
/**
 * @file Tilt.ino
 * @brief Pinoo ESP32 Shield — Eğim ve Darbe Sensörü kullanım örneği.
 *
 * Bu örnek Port 2'ye bağlı Eğim ve Darbe (Tilt) sensöründen eğim veya
 * darbe durumunu dijital olarak okumayı gösterir.
 *
 * Bilingual (TR/EN) Tilt & Vibration Sensor example for Pinoo ESP32 Shield.
 */

#include <Pinoo.h>

#if !defined(ARDUINO_ARCH_ESP32)
  #error "Bu ornek yalnizca Pinoo ESP32 Shield icin gecerlidir. / This example is only for Pinoo ESP32 Shield."
#endif

// Port 2 üzerinde Eğim/Darbe Sensörü / Tilt sensor on Port 2 (D17)
Pinoo_Tilt tilt(DOOR2);

void setup() {
  Serial.begin(115200);
  tilt.begin(); // Sensörü başlat / Initialize sensor
}

void loop() {
  // Sensör eğilmiş veya darbe almış mı kontrol et / Check tilt state
  bool egimVar = tilt.isTilted();

  Serial.print("Sensör Durumu / Sensor State: ");
  if (egimVar) {
    Serial.println("EGIM / DARBE VAR (TILTED / SHOCK)");
  } else {
    Serial.println("DENGEDE (BALANCED / NORMAL)");
  }

  delay(100);
}
```

### Ne göreceksin?

Seri monitörde (115200 baud) sensörü eğince ya da sarsınca `EGIM / DARBE VAR (TILTED / SHOCK)`, sabitken `DENGEDE (BALANCED / NORMAL)` yazar.

***

## 3. Kullanılan Fonksiyonlar

| Fonksiyon | Ne yapar? |
| --- | --- |
| `begin()` | Sensör pinini hazırlar. |
| `isTilted()` | Sensör eğilmiş ya da sarsılmışsa `true` döner. |
| `readValue()` | Sensörün ham değerini verir. |

***

## 4. Sık Yapılan Hatalar

| Belirti | Olası neden | Çözüm |
| --- | --- | --- |
| Derleme hatası `E13` | Modül dijital olmayan bir kapıya tanımlandı (Kapı 5, 9 ya da 10) | `DOOR1`, `DOOR2`, `DOOR3`, `DOOR4`, `DOOR6`, `DOOR7` ya da `DOOR8` kullan |
| Modül çalışmıyor | Kablo yanlış kapıya takılı ya da koddaki kapı farklı | Kabloyu ve koddaki `DOORn` ifadesini karşılaştır |

***

## Sonraki Adım

Diğer modülleri keşfetmek için [Modüllerin Kullanımı](led.md) bölümüne, hangi modülün hangi kapıya takıldığını görmek için [Kart Şeması](../basics/board-map.md) sayfasına bak.


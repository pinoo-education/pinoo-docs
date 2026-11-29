---
icon: material/gesture-tap-button
---

# Buton Modülü Nedir? Nasıl Kullanılır?

Buton modülü, kullanıcının sisteme manuel olarak giriş yapmasını sağlayan en temel mekanik dijital giriş elemanıdır. Bir tuşa basıldığında devreyi tamamlayarak karta lojik sinyal gönderir. Akıllı ev projelerinde tetikleyici olarak, oyunlarda kontrolör olarak veya cihazları başlatmak/durdurmak için sıkça kullanılır.

!!! info "Bilgi"

    **Takılabileceği kapılar:** Kapı 1, 2, 3, 4, 6, 7, 8 (dijital). Kapıların haritasını [Pinoo ESP32 Kart Şeması](../basics/board-map.md) sayfasında görebilirsin.

![Buton Modülü, Pinoo modül tablosunda öne çıkarılmış](../assets/modul-buton-modulu.jpg)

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
    RJ11_Kablo --> Modul["Buton Modülü"]
```

***

## 2. Pinoo SDK ile Kullanım (Arduino C++)

Aşağıdaki kod, bu modülün **Pinoo SDK** kullanılarak hazırlanmış örneğidir. Örnekte buton **Kapı 2**'ye, LED modülü **Kapı 1**'e bağlanmıştır. Arduino IDE'de **Dosya > Örnekler > Pinoo Modules > Pinoo\_ESP32 > Button** yolundan da açabilirsin.

```cpp
/**
 * @file Button.ino
 * @brief Pinoo ESP32 Shield — Buton modülü kullanım örneği.
 *
 * Bu örnek Port 2 üzerindeki buton modülünün durumunu okumayı ve 
 * Port 1 üzerindeki LED modülünü bu butona göre kontrol etmeyi gösterir.
 *
 * UYARI: Port 1 (D16) ve Port 2 (D17) dijital çıkış ve girişleri destekler.
 *
 * Bilingual (TR/EN) button example for Pinoo ESP32 Shield.
 */

#include <Pinoo.h>

#if !defined(ARDUINO_ARCH_ESP32)
  #error "Bu ornek yalnizca Pinoo ESP32 Shield icin gecerlidir. / This example is only for Pinoo ESP32 Shield."
#endif

// Port 2 üzerinde buton / Button on Port 2 (D17)
Pinoo_Button buton(DOOR2);

// Port 1 üzerinde LED / LED on Port 1 (D16)
Pinoo_Led led(DOOR1);

void setup() {
  Serial.begin(115200);

  buton.begin(); // Butonu başlat / Initialize button
  led.begin();   // LED'i başlat / Initialize LED
}

void loop() {
  // Buton basılı mı kontrol et / Check if button is pressed
  bool basili = buton.isPressed();

  if (basili) {
    led.turnOn(); // Buton basılı ise LED'i yak / Turn LED on if button is pressed
    Serial.println("Buton Basili / Button Pressed");
  } else {
    led.turnOff(); // Değilse LED'i söndür / Turn LED off if released
  }

  delay(50);
}
```

### Ne göreceksin?

Örnekte buton Kapı 2'ye, LED modülü Kapı 1'e takılıdır. Butona bastığında LED yanar ve seri monitörde (115200 baud) `Buton Basili / Button Pressed` yazar. Bırakınca LED söner.

***

## 3. Kullanılan Fonksiyonlar

| Fonksiyon | Ne yapar? |
| --- | --- |
| `begin()` | Buton pinini hazırlar. |
| `isPressed()` | Butona basılıyorsa `true` döner. |
| `readValue()` | Butonun ham değerini verir (`1` ya da `0`). |

***

## 4. Sık Yapılan Hatalar

| Belirti | Olası neden | Çözüm |
| --- | --- | --- |
| Derleme hatası `E13` | Modül dijital olmayan bir kapıya tanımlandı (Kapı 5, 9 ya da 10) | `DOOR1`, `DOOR2`, `DOOR3`, `DOOR4`, `DOOR6`, `DOOR7` ya da `DOOR8` kullan |
| Modül çalışmıyor | Kablo yanlış kapıya takılı ya da koddaki kapı farklı | Kabloyu ve koddaki `DOORn` ifadesini karşılaştır |

***

## Sonraki Adım

Diğer modülleri keşfetmek için [Modüllerin Kullanımı](led.md) bölümüne, hangi modülün hangi kapıya takıldığını görmek için [Kart Şeması](../basics/board-map.md) sayfasına bak.


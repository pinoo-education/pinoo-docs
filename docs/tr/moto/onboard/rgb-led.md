---
icon: material/palette
---

# RGB Led Nedir & Nasıl Kullanılır?

Pinoo Moto üzerinde ek bağlantıya ihtiyaç duymadan renk ve ışık kullanabileceğin **2 adet dahili RGB LED** vardır. Her LED'in rengini ayrı ayrı belirleyebilirsin.

***

## 1. Donanım ve Pin Yapısı

Bu bileşen Pinoo Moto kartı üzerinde doğrudan donanıma bağlıdır. Bu sayede harici bir RJ11 bağlantısına ihtiyacın olmaz.

| Özellik                   | Açıklama / Konum                     |
| ------------------------- | ------------------------------------ |
| **Pinoo Moto Bağlantısı** | Dahili (Kart Üzerinde)               |
| **Pin**                   | D9 (`PINOO_INTERNAL_RGB`)            |
| **Tür**                   | 2 adet RGB LED (NeoPixel), tek hatta |

Kartın sağ kenarında, **RGB1** ve **RGB2** yazan iki beyaz LED dahili RGB LED'lerdir. Kodda 0. LED RGB1'e, 1. LED RGB2'ye karşılık gelir:

![Pinoo Moto kartında dahili RGB LED'ler vurgulanmış](../assets/moto-kart-dahili-rgb-led.jpg)

### Veri Akış Diyagramı

```mermaid
graph LR
    PinooCard["Pinoo Moto (Dahili)"] -->|"Dahili (Pin 9)"| Modul["Dahili RGB LED"]
```

***

## 2. Pinoo SDK ile Kullanım (Arduino C++)

Aşağıdaki kod, bu bileşenin **Pinoo SDK** ile temel kullanımını gösteren kontrol uygulamasıdır.

```cpp
/**
 * @file RgbLed.ino
 * @brief Pinoo RGB LED (NeoPixel) modülü kullanımı.
 * 
 * Bu örnek Pinoo Moto kartındaki dahili RGB LED'lerin (D9 pinine bağlı 2 adet)
 * ve harici RGB LED modüllerinin nasıl kontrol edileceğini gösterir.
 * 
 * This example demonstrates how to control the on-board RGB LEDs (2 LEDs on Pin D9)
 * and external RGB LED modules on the Pinoo Moto board.
 */

#include <Pinoo.h>

// Dahili RGB LED'leri başlat (Varsayılan olarak D9 pini ve 2 LED)
// Initialize on-board RGB LEDs (Defaults to Pin D9 and 2 LEDs)
Pinoo_RgbLed dahiliRgb(PINOO_INTERNAL_RGB, 2);

// Not: Harici bir RGB LED şeridi kullanıyorsanız, port ve LED sayısını belirtebilirsiniz:
// Note: If using an external RGB LED strip, you can specify the port and LED count:
// Pinoo_RgbLed hariciRgb(DOOR1, 4); // Door 1'e bağlı 4 LED'li RGB modülü

void setup() {
  Serial.begin(9600);
  
  // RGB LED'leri başlat / Initialize RGB LEDs
  dahiliRgb.begin();
  
  // Parlaklığı ayarla (0 - 255) / Set brightness (0 - 255)
  dahiliRgb.setBrightness(50); 
  
  Serial.println("Pinoo RGB LED Hazir / RGB LED Ready");
}

void loop() {
  // 1. Adım: Dahili LED'leri farklı renklere ayarla
  // Step 1: Set on-board LEDs to different colors (Pixel 0: Red, Pixel 1: Green)
  Serial.println("Kirmizi ve Yesil / Red and Green");
  dahiliRgb.setColor(0, 255, 0, 0);   // 0. LED Kırmızı / 0th LED Red
  dahiliRgb.setColor(1, 0, 255, 0);   // 1. LED Yeşil / 1st LED Green
  delay(1000);

  // 2. Adım: Renkleri değiştir
  // Step 2: Swap the colors (Pixel 0: Blue, Pixel 1: Yellow)
  Serial.println("Mavi ve Sari / Blue and Yellow");
  dahiliRgb.setColor(0, 0, 0, 255);   // 0. LED Mavi / 0th LED Blue
  dahiliRgb.setColor(1, 255, 255, 0); // 1. LED Sarı / 1st LED Yellow
  delay(1000);

  // 3. Adım: Tüm LED'leri aynı anda Turkuaz yap
  // Step 3: Set all LEDs to Cyan simultaneously
  Serial.println("Turkuaz / Cyan (All)");
  dahiliRgb.setColorAll(0, 255, 255); // Tüm LED'ler Turkuaz / All LEDs Cyan
  delay(1000);

  // 4. Adım: LED'leri söndür
  // Step 4: Turn off all LEDs
  Serial.println("Sondur / Clear");
  dahiliRgb.clear();
  delay(1000);
}
```

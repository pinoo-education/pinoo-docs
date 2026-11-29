# Hareket Sensörü Nedir? Nasıl Kullanılır?

Hareket Sensörü (PIR - Pasif Kızılötesi Sensör), görüş alanındaki canlıların yaydığı kızılötesi dalgaları (ısı değişimlerini) algılayarak ortamda hareket olup olmadığını tespit eden dijital bir giriş sensörüdür. Akıllı ev ışıklandırmalarında, otomatik kapı sistemlerinde veya güvenlik alarm projelerinde sıkça tercih edilir.

!!! info "Bilgi"

    **Takılabileceği kapılar:** Kapı 1, Kapı 2 (dijital). Kapıların haritasını [Pinoo Moto Kart Şeması](../../moto/nedir/pinoo-moto-kart-semasi.md) sayfasında görebilirsin.

![Hareket (PIR) sensörü, Pinoo modül tablosunda öne çıkarılmış](../assets/moto-modul-hareket-sensoru.jpg)

***

## 1. Bağlantı ve Pin Yapısı

Bu modül Pinoo Moto üzerinde uygun özelliklere sahip bir kapıya (door) bağlanmalıdır.

| Kart Modeli    | Kullanılabilecek Kapılar (Doors) |
| -------------- | -------------------------------- |
| **Pinoo Moto** | Kapı 1, Kapı 2                   |

### Bağlantı Diyagramı

```mermaid
graph LR
    PinooCard["Pinoo Moto Kartı"] -->|"Kapı 1 veya Kapı 2 (Mor-Yeşil)"| RJ11_Kablo["RJ11 Bağlantı Kablosu"]
    RJ11_Kablo --> Modul["Hareket (PIR) Sensörü"]
```

***

## 2. Pinoo SDK ile Kullanım (Arduino C++)

Aşağıdaki kod, bu modülün **Pinoo SDK** kullanılarak hazırlanmış örneğidir. Örnekte modül **Kapı 1**'e bağlanmıştır. Arduino IDE'de **Dosya > Örnekler > Pinoo Modules > Pinoo\_Moto > Pir** yolundan da açabilirsin.

```cpp
/**
 * @file Pir.ino
 * @brief Bilingual (TR/EN) example for Pinoo PIR Motion Sensor module.
 * 
 * Bu örnek Door 1'e bağlı PIR Hareket Sensörünün kullanımını gösterir.
 * This example demonstrates usage of PIR Motion Sensor connected to Door 1.
 */

#include <Pinoo.h>

// Door 1'e bağlı PIR Hareket Sensörü / PIR Motion Sensor connected to Door 1 (Digital)
Pinoo_Pir motionSensor(DOOR1);

void setup() {
  Serial.begin(9600);
  motionSensor.begin(); // Sensörü başlat / Initialize sensor
}

void loop() {
  // Hareket algılandı mı kontrol et / Check if motion is detected
  bool motion = motionSensor.isMotionDetected();

  if (motion) {
    Serial.println("HAREKET ALGILANDI / MOTION DETECTED");
  } else {
    Serial.println("HAREKET YOK / NO MOTION");
  }

  delay(250);
}
```

### Ne göreceksin?

Seri monitörde hareket algılanınca `HAREKET ALGILANDI / MOTION DETECTED`, algılanmayınca `HAREKET YOK / NO MOTION` yazar.

***

## 3. Kullanılan Fonksiyonlar

| Fonksiyon            | Ne yapar?                                               |
| -------------------- | ------------------------------------------------------- |
| `begin()`            | Sensör pinini hazırlar.                                 |
| `isMotionDetected()` | Hareket algılanırsa `true` döner.                       |
| `readValue()`        | Sensörün ham değerini verir (`1` hareket var, `0` yok). |

***

## 4. Sık Yapılan Hatalar

| Belirti              | Olası neden                                          | Çözüm                                            |
| -------------------- | ---------------------------------------------------- | ------------------------------------------------ |
| Derleme hatası `E13` | Modül dijital olmayan bir kapıya tanımlandı          | `DOOR1` ya da `DOOR2` kullan                     |
| Modül çalışmıyor     | Kablo yanlış kapıya takılı ya da koddaki kapı farklı | Kabloyu ve koddaki `DOORn` ifadesini karşılaştır |

Daha fazla çözüm için [Sorun Giderme](../../moto/sorun-giderme.md) sayfasına bak.

***

## Sonraki Adım

Diğer modülleri keşfetmek için [Modüllerin Kullanımı](led-modulu-nedir-nasil-kullanilir.md) bölümüne, hangi modülün hangi kapıya takıldığını görmek için [Kart Şeması](../../moto/nedir/pinoo-moto-kart-semasi.md) sayfasına bak.

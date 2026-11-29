# Eğim & Darbe Sensörü Nedir? Nasıl Kullanılır?

Eğim ve Darbe Sensörü (Tilt & Vibration Sensor), içinde yer alan küçük metal bilyeler sayesinde sensörün eğim açısı değiştiğinde veya sarsıntı/darbe aldığında durumu algılayan dijital bir giriş modülüdür. Deprem algılayıcı projelerinde, hırsızlık alarmı sistemlerinde veya oyuncaklardaki devrilme tespitlerinde sıkça tercih edilir.

!!! info "Bilgi"

    **Takılabileceği kapılar:** Kapı 1, Kapı 2 (dijital). Kapıların haritasını [Pinoo Moto Kart Şeması](../../moto/nedir/pinoo-moto-kart-semasi.md) sayfasında görebilirsin.

![Eğim ve Darbe sensörü, Pinoo modül tablosunda öne çıkarılmış](../assets/moto-modul-egim-darbe-sensoru.jpg)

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
    RJ11_Kablo --> Modul["Eğim ve Darbe Sensörü"]
```

***

## 2. Pinoo SDK ile Kullanım (Arduino C++)

Aşağıdaki kod, bu modülün **Pinoo SDK** kullanılarak hazırlanmış örneğidir. Örnekte modül **Kapı 1**'e bağlanmıştır. Arduino IDE'de **Dosya > Örnekler > Pinoo Modules > Pinoo\_Moto > Tilt** yolundan da açabilirsin.

```cpp
/**
 * @file Tilt.ino
 * @brief Bilingual (TR/EN) example for Pinoo Tilt/Vibration Sensor module.
 * 
 * Bu örnek Door 1'e bağlı Eğim ve Darbe Sensörünün kullanımını gösterir.
 * This example demonstrates usage of Tilt and Vibration Sensor connected to Door 1.
 */

#include <Pinoo.h>

// Door 1'e bağlı Eğim/Darbe Sensörü / Tilt sensor connected to Door 1 (Digital)
Pinoo_Tilt tiltSensor(DOOR1);

void setup() {
  Serial.begin(9600);
  tiltSensor.begin(); // Sensörü başlat / Initialize sensor
}

void loop() {
  // Eğim/darbe algılandı mı oku / Check if tilted
  bool tilted = tiltSensor.isTilted();

  Serial.print("Sensor Durumu: ");
  if (tilted) {
    Serial.println("EGIM-DARBE ALGILANDI / TILT DETECTED");
  } else {
    Serial.println("NORMAL");
  }

  delay(100);
}
```

### Ne göreceksin?

Seri monitörde sensörü eğince ya da sarsınca `EGIM-DARBE ALGILANDI / TILT DETECTED`, sabitken `NORMAL` yazar.

***

## 3. Kullanılan Fonksiyonlar

| Fonksiyon     | Ne yapar?                                      |
| ------------- | ---------------------------------------------- |
| `begin()`     | Sensör pinini hazırlar.                        |
| `isTilted()`  | Sensör eğilmiş ya da sarsılmışsa `true` döner. |
| `readValue()` | Sensörün ham değerini verir.                   |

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

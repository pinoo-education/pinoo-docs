# Ultrasonik Mesafe Sensörü Nedir? Nasıl Kullanılır?

Ultrasonik mesafe sensörü (HC-SR04), insan kulağının duyamadığı yüksek frekanslı bir ses gönderir ve sesin bir nesneye çarpıp geri dönme süresini ölçer. Bu süreden nesneye olan uzaklığı santimetre cinsinden hesaplar. Engelden kaçan robotlarda, park sensörü ve seviye ölçümü gibi projelerde kullanılır.

!!! info "Bilgi"

    **Takılabileceği kapılar:** Kapı 1, Kapı 2 (dijital, çift sinyal). Kapıların haritasını [Pinoo Moto Kart Şeması](../../moto/nedir/pinoo-moto-kart-semasi.md) sayfasında görebilirsin.

![Ultrasonik mesafe sensörü, Pinoo modül tablosunda öne çıkarılmış](../assets/moto-modul-ultrasonik-mesafe-sensoru.jpg)

***

## 1. Bağlantı ve Pin Yapısı

Bu modül Pinoo Moto üzerinde uygun özelliklere sahip bir kapıya (door) bağlanmalıdır.

| Kart Modeli    | Kullanılabilecek Kapılar (Doors) |
| -------------- | -------------------------------- |
| **Pinoo Moto** | Kapı 1, Kapı 2                   |

!!! warning "Dikkat"

    Ultrasonik sensör iki dijital pin kullanır: **TRIG** (ses gönderme, kapının pin2'si) ve **ECHO** (yansımayı dinleme, kapının pin4'ü). Bu yüzden yalnızca **Kapı 1** ya da **Kapı 2**'ye bağlanır. Kapı 3 yalnızca analog, Kapı 4 ise I2C hattıdır. Kapı 1'e takılıyken kartın üzerindeki LED hızlı hızlı yanıp söner, bu normaldir: TRIG pini (D13) dahili LED ile aynı pindir.

### Bağlantı Diyagramı

```mermaid
graph LR
    PinooCard["Pinoo Moto Kartı"] -->|"Kapı 1 veya Kapı 2 (Mor-Yeşil)"| RJ11_Kablo["RJ11 Bağlantı Kablosu"]
    RJ11_Kablo --> Modul["Ultrasonik Mesafe Sensörü"]
```

***

## 2. Pinoo SDK ile Kullanım (Arduino C++)

Aşağıdaki kod, bu modülün **Pinoo SDK** kullanılarak hazırlanmış örneğidir. Örnekte modül **Kapı 1**'e bağlanmıştır. Arduino IDE'de **Dosya > Örnekler > Pinoo Modules > Pinoo\_Moto > DistanceSensor** yolundan da açabilirsin.

```cpp
/**
 * @file DistanceSensor.ino
 * @brief Bilingual (TR/EN) example for Pinoo Distance Sensor module.
 * 
 * Bu örnek Door 1'e bağlı HC-SR04 Mesafe Sensörü modülünün kullanımını gösterir.
 * This example demonstrates usage of HC-SR04 Distance Sensor module connected to Door 1.
 */

#include <Pinoo.h>

// Door 1'e bağlı Mesafe Sensörü / Distance Sensor connected to Door 1 (Dual Signal)
Pinoo_DistanceSensor distanceSensor(DOOR1);

void setup() {
  Serial.begin(9600);
  distanceSensor.begin(); // Sensörü başlat / Initialize sensor
}

void loop() {
  // Mesafeyi santimetre olarak ölç / Measure distance in cm
  float distance = distanceSensor.getDistance();

  // Değeri seri port ekrana yazdır / Print value to Serial monitor
  Serial.print("Mesafe / Distance: ");
  if (distance >= 0) {
    Serial.print(distance);
    Serial.println(" cm");
  } else {
    Serial.println("Okunamadi / Out of Range");
  }

  delay(200);
}
```

### Ne göreceksin?

Seri monitörde `Mesafe / Distance: .. cm` yazar. Sensörün önüne elini yaklaştırdıkça değer küçülür. Nesne algılanamazsa `Okunamadi / Out of Range` yazar.

***

## 3. Kullanılan Fonksiyonlar

| Fonksiyon       | Ne yapar?                                                                                      |
| --------------- | ---------------------------------------------------------------------------------------------- |
| `begin()`       | Sensör pinlerini hazırlar.                                                                     |
| `getDistance()` | Mesafeyi santimetre (cm) olarak verir. Yansıma gelmezse (nesne çok uzak ya da yok) `-1` döner. |

***

## 4. Sık Yapılan Hatalar

| Belirti              | Olası neden                                          | Çözüm                                            |
| -------------------- | ---------------------------------------------------- | ------------------------------------------------ |
| Derleme hatası `E02` | Modül çift sinyalli dijital kapı istiyor             | `DOOR1` ya da `DOOR2` kullan                     |
| Modül çalışmıyor     | Kablo yanlış kapıya takılı ya da koddaki kapı farklı | Kabloyu ve koddaki `DOORn` ifadesini karşılaştır |

Daha fazla çözüm için [Sorun Giderme](../../moto/sorun-giderme.md) sayfasına bak.

***

## Sonraki Adım

Diğer modülleri keşfetmek için [Modüllerin Kullanımı](led-modulu-nedir-nasil-kullanilir.md) bölümüne, hangi modülün hangi kapıya takıldığını görmek için [Kart Şeması](../../moto/nedir/pinoo-moto-kart-semasi.md) sayfasına bak.

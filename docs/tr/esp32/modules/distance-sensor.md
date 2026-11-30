---
icon: material/ruler
---

# Ultrasonik Mesafe Sensörü Nedir? Nasıl Kullanılır?

Ultrasonik mesafe sensörü (HC-SR04), insan kulağının duyamadığı yüksek frekanslı bir ses gönderir ve sesin bir nesneye çarpıp geri dönme süresini ölçer. Bu süreden nesneye olan uzaklığı santimetre cinsinden hesaplar. Engelden kaçan robotlarda, park sensörü ve seviye ölçümü gibi projelerde kullanılır.

!!! info "Bilgi"

    **Takılabileceği kapılar:** Kapı 3, 4, 6, 7, 8 (dijital, çift sinyal). Kapıların haritasını [Pinoo ESP32 Kart Şeması](../basics/board-map.md) sayfasında görebilirsin.

![Ultrasonik Mesafe Sensörü, Pinoo modül tablosunda öne çıkarılmış](../assets/modul-ultrasonik-mesafe-sensoru.jpg)

***

## 1. Bağlantı ve Pin Yapısı

Bu modül Pinoo ESP32 üzerinde uygun özelliklere sahip bir kapıya (door) bağlanmalıdır.

| Kart Modeli | Kullanılabilecek Kapılar (Doors) |
| --- | --- |
| **Pinoo ESP32** | Kapı 3, 4, 6, 7, 8 |

!!! warning "Dikkat"

    Ultrasonik sensör iki dijital pin kullanır: **TRIG** (ses gönderme, kapının pin2'si) ve **ECHO** (yansımayı dinleme, kapının pin4'ü). Bu yüzden iki sinyalli dijital kapılara takılır. Sensör 5V ile çalıştığı için 5V veren **Kapı 3, 4 ya da 7**'yi tercih et; Kapı 6 ve 8 modüle 3,3V verir.

### Bağlantı Diyagramı

```mermaid
graph LR
    PinooCard["Pinoo ESP32 Kartı"] -->|"Çift sinyalli dijital kapı (3, 4, 6, 7, 8)"| RJ11_Kablo["RJ11 Bağlantı Kablosu"]
    RJ11_Kablo --> Modul["Ultrasonik Mesafe Sensörü"]
```

***

## 2. Pinoo SDK ile Kullanım (Arduino C++)

Aşağıdaki kod, bu modülün **Pinoo SDK** kullanılarak hazırlanmış örneğidir. Örnekte modül **Kapı 7**'ye bağlanmıştır. Arduino IDE'de **Dosya > Örnekler > Pinoo Modules > Pinoo\_ESP32 > DistanceSensor** yolundan da açabilirsin.

```cpp
/**
 * @file DistanceSensor.ino
 * @brief Pinoo ESP32 Shield — Mesafe sensörü kullanım örneği.
 *
 * Bu örnek Port 7'ye bağlı ultrasonik mesafe sensöründen (HC-SR04) 
 * santimetre cinsinden mesafe ölçmeyi gösterir.
 *
 * UYARI: Port 7 çift yönlü dijital/analog pindir (Trig=D25, Echo=D26).
 *
 * Bilingual (TR/EN) ultrasonic distance sensor example for Pinoo ESP32 Shield.
 */

#include <Pinoo.h>

#if !defined(ARDUINO_ARCH_ESP32)
  #error "Bu ornek yalnizca Pinoo ESP32 Shield icin gecerlidir. / This example is only for Pinoo ESP32 Shield."
#endif

// Port 7 üzerinde mesafe sensörü / Distance sensor on Port 7 (Trig=D25, Echo=D26)
Pinoo_DistanceSensor mesafe(DOOR7);

void setup() {
  Serial.begin(115200);
  mesafe.begin(); // Sensörü başlat / Initialize sensor
}

void loop() {
  // Mesafeyi santimetre olarak ölç / Measure distance in cm
  float cm = mesafe.getDistance();

  Serial.print("Mesafe / Distance: ");
  Serial.print(cm);
  Serial.println(" cm");

  delay(200);
}
```

### Ne göreceksin?

Seri monitörde (115200 baud) `Mesafe / Distance: .. cm` yazar. Sensörün önüne elini yaklaştırdıkça değer küçülür. Yansıma gelmezse `-1` yazar.

***

## 3. Kullanılan Fonksiyonlar

| Fonksiyon | Ne yapar? |
| --- | --- |
| `begin()` | Sensör pinlerini hazırlar. |
| `getDistance()` | Mesafeyi santimetre (cm) olarak verir. Yansıma gelmezse (nesne çok uzak ya da yok) `-1` döner. |

***

## 4. Sık Yapılan Hatalar

| Belirti | Olası neden | Çözüm |
| --- | --- | --- |
| Derleme hatası `E02` | Modül iki dijital sinyalli bir kapı istiyor | `DOOR3`, `DOOR4`, `DOOR6`, `DOOR7` ya da `DOOR8` kullan |
| Modül çalışmıyor | Kablo yanlış kapıya takılı ya da koddaki kapı farklı | Kabloyu ve koddaki `DOORn` ifadesini karşılaştır |

***

## Sonraki Adım

Diğer modülleri keşfetmek için [Modüllerin Kullanımı](led.md) bölümüne, hangi modülün hangi kapıya takıldığını görmek için [Kart Şeması](../basics/board-map.md) sayfasına bak.


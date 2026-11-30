---
icon: material/volume-high
---

# Buzzer Modülü Nedir? Nasıl Kullanılır?

Buzzer modülü, projelerimizde sesli uyarı veya melodiler çalmak için kullandığımız küçük bir ses çıkış elemanıdır. Alarm sistemlerinde, geri sayım devrelerinde veya basılan tuşlara sesli tepki vermek amacıyla kullanılır.

!!! info "Bilgi"

    **Takılabileceği kapılar:** Kapı 1, 2, 3, 4, 6, 7, 8 (dijital). Kapıların haritasını [Pinoo ESP32 Kart Şeması](../basics/board-map.md) sayfasında görebilirsin.

![Buzzer Modülü, Pinoo modül tablosunda öne çıkarılmış](../assets/modul-buzzer-modulu.jpg)

***

## 1. Bağlantı ve Pin Yapısı

Bu modül Pinoo ESP32 üzerinde uygun özelliklere sahip bir kapıya (door) bağlanmalıdır.

| Kart Modeli | Kullanılabilecek Kapılar (Doors) |
| --- | --- |
| **Pinoo ESP32** | Kapı 1, 2, 3, 4, 6, 7, 8 |

!!! info "Bilgi"

    Bu modül **aktif buzzer**dır: kendi osilatörü vardır, tek bir sabit tonda öter ve yalnızca açılır / kapanır, frekansı değiştirilemez. Kapıya bağlı modül için `Pinoo_Buzzer buzzer(DOOR3);` yazman yeterlidir, tür otomatik olarak aktif seçilir.

!!! warning "Dikkat"

    Kapı 5 ve Kapı 9 yalnız giriş kapısıdır, yani modüle sinyal gönderemez. Kapı 10 ise I2C hattıdır. Bu modül o kapılara takılmaz.

### Bağlantı Diyagramı

```mermaid
graph LR
    PinooCard["Pinoo ESP32 Kartı"] -->|"Dijital kapı (1-4 ya da 6-8)"| RJ11_Kablo["RJ11 Bağlantı Kablosu"]
    RJ11_Kablo --> Modul["Buzzer Modülü"]
```

***

## 2. Pinoo SDK ile Kullanım (Arduino C++)

Aşağıdaki kod, bu modülün **Pinoo SDK** kullanılarak hazırlanmış örneğidir. Örnekte modül **Kapı 3**'e bağlanmıştır. Arduino IDE'de **Dosya > Örnekler > Pinoo Modules > Pinoo\_ESP32 > Buzzer** yolundan da açabilirsin.

```cpp
/**
 * @file Buzzer.ino
 * @brief Pinoo ESP32 Shield — Buzzer modülü kullanım örneği.
 *
 * Bu örnek Port 3'e bağlı Buzzer modülünün (aktif buzzer) nasıl kontrol edileceğini gösterir.
 * Aktif buzzer tek bir sabit tonda öter, yalnızca açılır ve kapanır.
 * Kapı (DOOR) verildiğinde SDK otomatik olarak aktif buzzer seçer.
 *
 * Bilingual (TR/EN) active buzzer module example for Pinoo ESP32 Shield.
 * The Buzzer module is an active buzzer: a single fixed tone, on/off only.
 */

#include <Pinoo.h>

#if !defined(ARDUINO_ARCH_ESP32)
  #error "Bu ornek yalnizca Pinoo ESP32 Shield icin gecerlidir. / This example is only for Pinoo ESP32 Shield."
#endif

// Port 3 üzerinde Buzzer modülü / Buzzer module on Port 3 (Pin A = D18)
Pinoo_Buzzer buzzer(DOOR3);

void setup() {
  buzzer.begin(); // Buzzer'ı başlat / Initialize buzzer
}

void loop() {
  // Buzzer'ı aç / Turn the buzzer on
  buzzer.turnOn();
  delay(500);

  // Buzzer'ı kapat / Turn the buzzer off
  buzzer.turnOff();
  delay(500);

  // 200 ms'lik kısa bir bip sesi / A short 200 ms beep
  // (aktif buzzer'da frekans değeri yok sayılır / the frequency is ignored on an active buzzer)
  buzzer.playTone(1000, 200);
  delay(1000);
}
```

### Ne göreceksin?

Buzzer yarım saniye öter, yarım saniye susar, sonra 200 milisaniyelik kısa bir bip çalar ve bir saniye bekler.

***

## 3. Kullanılan Fonksiyonlar

| Fonksiyon | Ne yapar? |
| --- | --- |
| `begin()` | Buzzer pinini hazırlar. |
| `turnOn()` | Buzzer'ı açar (sürekli öter). |
| `turnOff() / stop()` | Buzzer'ı kapatır. |
| `playTone(frekans, süre)` | Belirtilen süre (ms) kadar öter ve bekler. Aktif buzzer'da frekans değeri yok sayılır. |

***

## 4. Sık Yapılan Hatalar

| Belirti | Olası neden | Çözüm |
| --- | --- | --- |
| Derleme hatası `E13` | Modül dijital olmayan bir kapıya tanımlandı (Kapı 5, 9 ya da 10) | `DOOR1`, `DOOR2`, `DOOR3`, `DOOR4`, `DOOR6`, `DOOR7` ya da `DOOR8` kullan |
| Modül çalışmıyor | Kablo yanlış kapıya takılı ya da koddaki kapı farklı | Kabloyu ve koddaki `DOORn` ifadesini karşılaştır |
| Melodi çalmıyor, hep aynı ses | Modül aktif buzzer, frekansı değiştirilemez | Farklı notalar için pasif buzzer gerekir. Pinoo ESP32'de dahili buzzer yoktur |

***

## Sonraki Adım

Diğer modülleri keşfetmek için [Modüllerin Kullanımı](led.md) bölümüne, hangi modülün hangi kapıya takıldığını görmek için [Kart Şeması](../basics/board-map.md) sayfasına bak.


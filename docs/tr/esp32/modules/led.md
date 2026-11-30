---
icon: material/led-on
---

# LED Modülü Nedir? Nasıl Kullanılır?

LED modülü, elektrik enerjisini ışığa dönüştüren en temel çıkış elemanıdır. Projelerimizde görsel geri bildirim almak, durum belirtmek (açık/kapalı, hata durumu vb.) veya basit bir aydınlatma sistemi yapmak için kullanılır.

!!! info "Bilgi"

    **Takılabileceği kapılar:** Kapı 1, 2, 3, 4, 6, 7, 8 (dijital). Kapıların haritasını [Pinoo ESP32 Kart Şeması](../basics/board-map.md) sayfasında görebilirsin.

![LED Modülü, Pinoo modül tablosunda öne çıkarılmış](../assets/modul-led-modulu.jpg)

***

## 1. Bağlantı ve Pin Yapısı

Bu modül Pinoo ESP32 üzerinde uygun özelliklere sahip bir kapıya (door) bağlanmalıdır.

| Kart Modeli | Kullanılabilecek Kapılar (Doors) |
| --- | --- |
| **Pinoo ESP32** | Kapı 1, 2, 3, 4, 6, 7, 8 |

!!! warning "Dikkat"

    Kapı 5 ve Kapı 9 yalnız giriş kapısıdır, yani modüle sinyal gönderemez. Kapı 10 ise I2C hattıdır. Bu modül o kapılara takılmaz.

### Bağlantı Diyagramı

```mermaid
graph LR
    PinooCard["Pinoo ESP32 Kartı"] -->|"Dijital kapı (1-4 ya da 6-8)"| RJ11_Kablo["RJ11 Bağlantı Kablosu"]
    RJ11_Kablo --> Modul["LED Modülü"]
```

***

## 2. Pinoo SDK ile Kullanım (Arduino C++)

Aşağıdaki kod, bu modülün **Pinoo SDK** kullanılarak hazırlanmış örneğidir. Örnekte modül **Kapı 1**'e bağlanmıştır. Arduino IDE'de **Dosya > Örnekler > Pinoo Modules > Pinoo\_ESP32 > Led** yolundan da açabilirsin.

```cpp
/**
 * @file Led.ino
 * @brief Pinoo ESP32 Shield — LED modülü kullanım örneği.
 *
 * Bu örnek Port 1'e bağlı LED modülünü yakıp söndürmeyi (Blink) gösterir.
 *
 * Bilingual (TR/EN) LED module example for Pinoo ESP32 Shield.
 */

#include <Pinoo.h>

#if !defined(ARDUINO_ARCH_ESP32)
  #error "Bu ornek yalnizca Pinoo ESP32 Shield icin gecerlidir. / This example is only for Pinoo ESP32 Shield."
#endif

// Port 1 üzerinde LED modülü / LED module on Port 1 (Pin A = D16)
Pinoo_Led led(DOOR1);

void setup() {
  led.begin(); // LED modülünü başlat / Initialize LED
}

void loop() {
  // LED'i yak / Turn LED on
  led.turnOn();
  delay(1000);

  // LED'i söndür / Turn LED off
  led.turnOff();
  delay(1000);

  // LED durumunu tersine çevir (yanıyorsa söner, sönükse yanar)
  // Toggle LED state (on -> off / off -> on)
  led.toggle();
  delay(500);
  led.toggle();
  delay(500);
}
```

### Ne göreceksin?

LED bir saniye yanar, bir saniye söner. Ardından `toggle()` ile iki kez yarım saniyelik yanıp sönme yapar.

***

## 3. Kullanılan Fonksiyonlar

| Fonksiyon | Ne yapar? |
| --- | --- |
| `begin()` | LED pinini hazırlar. `setup()` içinde bir kez çağrılır. |
| `turnOn() / turnOff()` | LED'i yakar / söndürür. |
| `toggle()` | LED'in durumunu tersine çevirir. |
| `setBrightness(0-255)` | LED parlaklığını ayarlar. |
| `isOn()` | LED yanıyorsa `true` döner. |

***

## 4. Sık Yapılan Hatalar

| Belirti | Olası neden | Çözüm |
| --- | --- | --- |
| Derleme hatası `E13` | Modül dijital olmayan bir kapıya tanımlandı (Kapı 5, 9 ya da 10) | `DOOR1`, `DOOR2`, `DOOR3`, `DOOR4`, `DOOR6`, `DOOR7` ya da `DOOR8` kullan |
| Modül çalışmıyor | Kablo yanlış kapıya takılı ya da koddaki kapı farklı | Kabloyu ve koddaki `DOORn` ifadesini karşılaştır |
| LED hiç yanmıyor | `begin()` çağrılmamış ya da LED ters takılı | `setup()` içinde `led.begin()` yaz, kablo bağlantısını kontrol et |

***

## Sonraki Adım

Diğer modülleri keşfetmek için [Modüllerin Kullanımı](led.md) bölümüne, hangi modülün hangi kapıya takıldığını görmek için [Kart Şeması](../basics/board-map.md) sayfasına bak.


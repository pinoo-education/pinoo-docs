# LED Modülü Nedir? Nasıl Kullanılır?

LED modülü, elektrik enerjisini ışığa dönüştüren en temel çıkış elemanıdır. Projelerimizde görsel geri bildirim almak, durum belirtmek (açık/kapalı, hata durumu vb.) veya basit bir aydınlatma sistemi yapmak için kullanılır.

!!! info "Bilgi"

    **Takılabileceği kapılar:** Kapı 1, Kapı 2 (dijital). Kapıların haritasını [Pinoo Moto Kart Şeması](../../moto/nedir/pinoo-moto-kart-semasi.md) sayfasında görebilirsin.

![LED modülleri (yeşil, sarı, kırmızı), Pinoo modül tablosunda öne çıkarılmış](../assets/moto-modul-led-modulu.jpg)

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
    RJ11_Kablo --> Modul["LED Modülü"]
```

***

## 2. Pinoo SDK ile Kullanım (Arduino C++)

Aşağıdaki kod, bu modülün **Pinoo SDK** kullanılarak hazırlanmış örneğidir. Örnekte modül **Kapı 1**'e bağlanmıştır. Arduino IDE'de **Dosya > Örnekler > Pinoo Modules > Pinoo\_Moto > Led** yolundan da açabilirsin.

```cpp
/**
 * @file Led.ino
 * @brief Bilingual (TR/EN) example for Pinoo Led module.
 * 
 * Bu örnek Door 1'e bağlı bir Led modülünün nasıl kontrol edileceğini gösterir.
 * This example demonstrates how to control a Led module connected to Door 1.
 */

#include <Pinoo.h>

// Door 1'e bağlı LED modülü / LED module connected to Door 1
Pinoo_Led led(DOOR1);

void setup() {
  led.begin(); // LED'i başlat / Initialize LED
}

void loop() {
  // LED'i yak / Turn LED on
  led.turnOn();
  delay(1000);

  // LED'i söndür / Turn LED off
  led.turnOff();
  delay(1000);

  // LED durumunu tersine çevir / Toggle LED state
  led.toggle();
  delay(500);
  led.toggle();
  delay(500);
}
```

### Ne göreceksin?

LED bir saniye yanır, bir saniye söner. Ardından `toggle()` ile iki kez yarım saniyelik yanıp sönme yapar.

***

## 3. Kullanılan Fonksiyonlar

| Fonksiyon              | Ne yapar?                                               |
| ---------------------- | ------------------------------------------------------- |
| `begin()`              | LED pinini hazırlar. `setup()` içinde bir kez çağrılır. |
| `turnOn() / turnOff()` | LED'i yakar / söndürür.                                 |
| `toggle()`             | LED'in durumunu tersine çevirir.                        |
| `setBrightness(0-255)` | LED parlaklığını ayarlar.                               |
| `isOn()`               | LED yanıyorsa `true` döner.                             |

***

## 4. Sık Yapılan Hatalar

| Belirti              | Olası neden                                          | Çözüm                                                             |
| -------------------- | ---------------------------------------------------- | ----------------------------------------------------------------- |
| Derleme hatası `E13` | Modül dijital olmayan bir kapıya tanımlandı          | `DOOR1` ya da `DOOR2` kullan                                      |
| Modül çalışmıyor     | Kablo yanlış kapıya takılı ya da koddaki kapı farklı | Kabloyu ve koddaki `DOORn` ifadesini karşılaştır                  |
| LED hiç yanmıyor     | `begin()` çağrılmamış ya da LED ters takılı          | `setup()` içinde `led.begin()` yaz, kablo bağlantısını kontrol et |

Daha fazla çözüm için [Sorun Giderme](../../moto/sorun-giderme.md) sayfasına bak.

***

## Sonraki Adım

Diğer modülleri keşfetmek için [Modüllerin Kullanımı](led-modulu-nedir-nasil-kullanilir.md) bölümüne, hangi modülün hangi kapıya takıldığını görmek için [Kart Şeması](../../moto/nedir/pinoo-moto-kart-semasi.md) sayfasına bak.

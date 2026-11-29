# Buzzer Modülü Nedir? Nasıl Kullanılır?

Buzzer modülü, projelerimizde sesli uyarı vermek için kullandığımız küçük bir ses çıkış elemanıdır. Alarm sistemlerinde, geri sayım devrelerinde veya basılan tuşlara sesli tepki vermek amacıyla kullanılır.

!!! info "Bilgi"

    **Takılabileceği kapılar:** Kapı 1, Kapı 2 (dijital). Kapıların haritasını [Pinoo Moto Kart Şeması](../../moto/nedir/pinoo-moto-kart-semasi.md) sayfasında görebilirsin.

![Buzzer modülü, Pinoo modül tablosunda öne çıkarılmış](../assets/moto-modul-buzzer-modulu.jpg)

***

## 1. Bağlantı ve Pin Yapısı

Bu modül Pinoo Moto üzerinde uygun özelliklere sahip bir kapıya (door) bağlanmalıdır.

| Kart Modeli    | Kullanılabilecek Kapılar (Doors) |
| -------------- | -------------------------------- |
| **Pinoo Moto** | Kapı 1, Kapı 2                   |

!!! warning "Dikkat"

    Bu modül **aktif buzzer**dır: kendi osilatörü vardır, tek bir sabit tonda öter ve yalnızca açılır / kapanır, frekansı değiştirilemez. Kapıya bağlı modül için `Pinoo_Buzzer buzzer(DOOR2);` yazman yeterlidir, tür otomatik olarak aktif seçilir. Farklı frekanslarda melodi çalmak istiyorsan kartın üzerindeki **dahili pasif buzzer**ı kullan, bkz. [Dahili Buzzer](../dahili-bilesenlerin-kullanimi/dahili-buzzer-nasil-kullanilir.md).

### Bağlantı Diyagramı

```mermaid
graph LR
    PinooCard["Pinoo Moto Kartı"] -->|"Kapı 1 veya Kapı 2 (Mor-Yeşil)"| RJ11_Kablo["RJ11 Bağlantı Kablosu"]
    RJ11_Kablo --> Modul["Buzzer Modülü"]
```

***

## 2. Pinoo SDK ile Kullanım (Arduino C++)

Aşağıdaki kod, bu modülün **Pinoo SDK** kullanılarak hazırlanmış örneğidir. Örnekte modül **Kapı 2**'ye bağlanmıştır. Arduino IDE'de **Dosya > Örnekler > Pinoo Modules > Pinoo\_Moto > Buzzer** yolundan da açabilirsin.

```cpp
/**
 * @file Buzzer.ino
 * @brief Bilingual (TR/EN) example for Pinoo Buzzer module.
 * 
 * Bu örnek Door 2'ye bağlı Buzzer modülünün (aktif buzzer) nasıl kontrol edileceğini gösterir.
 * Aktif buzzer tek bir sabit tonda öter, yalnızca açılır ve kapanır.
 * Kartın üzerindeki dahili buzzer pasiftir ve farklı frekanslarda melodi çalabilir:
 * onun için Internal_Components örneğine bak.
 * 
 * This example demonstrates how to control the Buzzer module (active buzzer) connected to Door 2.
 * An active buzzer makes a single fixed tone, it can only be switched on and off.
 * The on-board buzzer is passive and can play different frequencies: see the
 * Internal_Components example.
 */

#include <Pinoo.h>

// Door 2'ye bağlı Buzzer modülü / Buzzer module connected to Door 2
// Kapı (Door) verildiğinde otomatik olarak aktif buzzer seçilir.
// A Door means the external module, so ACTIVE_BUZZER is selected automatically.
Pinoo_Buzzer buzzer(DOOR2);

void setup() {
  buzzer.begin(); // Buzzer'ı başlat / Initialize Buzzer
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

| Fonksiyon                 | Ne yapar?                                                                              |
| ------------------------- | -------------------------------------------------------------------------------------- |
| `begin()`                 | Buzzer pinini hazırlar.                                                                |
| `turnOn()`                | Buzzer'ı açar (sürekli öter).                                                          |
| `turnOff() / stop()`      | Buzzer'ı kapatır.                                                                      |
| `playTone(frekans, süre)` | Belirtilen süre (ms) kadar öter ve bekler. Aktif buzzer'da frekans değeri yok sayılır. |

***

## 4. Sık Yapılan Hatalar

| Belirti                       | Olası neden                                          | Çözüm                                             |
| ----------------------------- | ---------------------------------------------------- | ------------------------------------------------- |
| Derleme hatası `E13`          | Modül dijital olmayan bir kapıya tanımlandı          | `DOOR1` ya da `DOOR2` kullan                      |
| Modül çalışmıyor              | Kablo yanlış kapıya takılı ya da koddaki kapı farklı | Kabloyu ve koddaki `DOORn` ifadesini karşılaştır  |
| Melodi çalmıyor, hep aynı ses | Modül aktif buzzer, frekansı değiştirilemez          | Melodi için kartın dahili pasif buzzer'ını kullan |

Daha fazla çözüm için [Sorun Giderme](../../moto/sorun-giderme.md) sayfasına bak.

***

## Sonraki Adım

Diğer modülleri keşfetmek için [Modüllerin Kullanımı](led-modulu-nedir-nasil-kullanilir.md) bölümüne, hangi modülün hangi kapıya takıldığını görmek için [Kart Şeması](../../moto/nedir/pinoo-moto-kart-semasi.md) sayfasına bak.

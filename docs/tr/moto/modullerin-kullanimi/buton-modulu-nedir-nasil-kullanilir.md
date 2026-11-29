# Buton Modülü Nedir? Nasıl Kullanılır?

Buton modülü, kullanıcının sisteme manuel olarak giriş yapmasını sağlayan en temel mekanik dijital giriş elemanıdır. Bir tuşa basıldığında devreyi tamamlayarak karta lojik sinyal gönderir. Akıllı ev projelerinde tetikleyici olarak, oyunlarda kontrolör olarak veya cihazları başlatmak/durdurmak için sıkça kullanılır.

!!! info "Bilgi"

    **Takılabileceği kapılar:** Kapı 1, Kapı 2 (dijital). Kapıların haritasını [Pinoo Moto Kart Şeması](../../moto/nedir/pinoo-moto-kart-semasi.md) sayfasında görebilirsin.

![Buton modülü, Pinoo modül tablosunda öne çıkarılmış](../assets/moto-modul-buton-modulu.jpg)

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
    RJ11_Kablo --> Modul["Buton Modülü"]
```

***

## 2. Pinoo SDK ile Kullanım (Arduino C++)

Aşağıdaki kod, bu modülün **Pinoo SDK** kullanılarak hazırlanmış örneğidir. Örnekte modül **Kapı 1**'e bağlanmıştır. Arduino IDE'de **Dosya > Örnekler > Pinoo Modules > Pinoo\_Moto > Button** yolundan da açabilirsin.

```cpp
/**
 * @file Button.ino
 * @brief Bilingual (TR/EN) example for Pinoo Button module.
 * 
 * Bu örnek Door 1'e bağlı Buton modülünün kullanımını gösterir.
 * This example demonstrates usage of Button module connected to Door 1.
 */

#include <Pinoo.h>

// Door 1'e bağlı Buton modülü / Button module connected to Door 1 (Digital)
Pinoo_Button button(DOOR1);

void setup() {
  Serial.begin(9600);
  button.begin(); // Butonu başlat / Initialize button
}

void loop() {
  // Buton basılı mı kontrol et / Check if button is pressed
  bool pressed = button.isPressed();

  Serial.print("Buton Durumu / Button State: ");
  if (pressed) {
    Serial.println("BASILDI / PRESSED");
  } else {
    Serial.println("SERBEST / RELEASED");
  }

  delay(100);
}
```

### Ne göreceksin?

Seri monitörde (9600 baud) butona basınca `BASILDI / PRESSED`, bırakınca `SERBEST / RELEASED` yazar.

***

## 3. Kullanılan Fonksiyonlar

| Fonksiyon     | Ne yapar?                                   |
| ------------- | ------------------------------------------- |
| `begin()`     | Buton pinini hazırlar.                      |
| `isPressed()` | Butona basılıyorsa `true` döner.            |
| `readValue()` | Butonun ham değerini verir (`1` ya da `0`). |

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

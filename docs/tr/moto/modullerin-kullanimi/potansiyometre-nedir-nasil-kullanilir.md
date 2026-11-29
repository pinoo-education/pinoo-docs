# Potansiyometre Nedir? Nasıl Kullanılır?

Potansiyometre modülü, dışarıdan fiziksel olarak döndürülerek direnç değeri değiştirilebilen ayarlı bir dirençtir. Karta gelen voltajı değiştirerek çalışır ve analog bir giriş elemanıdır. Robot kolların eklem hareketlerinde, radyo benzeri ses/parlaklık kısma/açma ayarlarında ve çeşitli oyunlarda kontrol elemanı olarak yaygın biçimde kullanılır.

!!! info "Bilgi"

    **Takılabileceği kapılar:** Kapı 3, Kapı 4 (analog). Kapıların haritasını [Pinoo Moto Kart Şeması](../../moto/nedir/pinoo-moto-kart-semasi.md) sayfasında görebilirsin.

![Potansiyometre, Pinoo modül tablosunda öne çıkarılmış](../assets/moto-modul-potansiyometre.jpg)

***

## 1. Bağlantı ve Pin Yapısı

Bu modül Pinoo Moto üzerinde uygun özelliklere sahip bir kapıya (door) bağlanmalıdır.

| Kart Modeli    | Kullanılabilecek Kapılar (Doors) |
| -------------- | -------------------------------- |
| **Pinoo Moto** | Kapı 3, Kapı 4                   |

### Bağlantı Diyagramı

```mermaid
graph LR
    PinooCard["Pinoo Moto Kartı"] -->|"Kapı 3 (Kırmızı-Sarı) veya Kapı 4 (Kırmızı-Beyaz)"| RJ11_Kablo["RJ11 Bağlantı Kablosu"]
    RJ11_Kablo --> Modul["Potansiyometre Modülü"]
```

***

## 2. Pinoo SDK ile Kullanım (Arduino C++)

Aşağıdaki kod, bu modülün **Pinoo SDK** kullanılarak hazırlanmış örneğidir. Örnekte modül **Kapı 3**'e bağlanmıştır. Arduino IDE'de **Dosya > Örnekler > Pinoo Modules > Pinoo\_Moto > Potentiometer** yolundan da açabilirsin.

```cpp
/**
 * @file Potentiometer.ino
 * @brief Bilingual (TR/EN) example for Pinoo Potentiometer module.
 * 
 * Bu örnek Door 3'e bağlı Potansiyometre modülünün kullanımını gösterir.
 * This example demonstrates usage of Potentiometer module connected to Door 3.
 */

#include <Pinoo.h>

// Door 3'e bağlı Potansiyometre / Potentiometer connected to Door 3 (Analog)
Pinoo_Potentiometer pot(DOOR3);

void setup() {
  Serial.begin(9600);
  pot.begin(); // Sensörü başlat / Initialize potentiometer
}

void loop() {
  // Değerleri oku / Read raw value and percentage position
  int raw = pot.readValue();
  int percent = pot.getValuePercentage();

  Serial.print("Potansiyometre: ");
  Serial.print(raw);
  Serial.print(" (");
  Serial.print(percent);
  Serial.println("%)");

  delay(200);
}
```

### Ne göreceksin?

Seri monitörde `Potansiyometre: ham değer (yüzde%)` yazar. Düğmeyi çevirdikçe değer değişir.

***

## 3. Kullanılan Fonksiyonlar

| Fonksiyon              | Ne yapar?                                 |
| ---------------------- | ----------------------------------------- |
| `begin()`              | Pot pinini hazırlar.                      |
| `readValue()`          | Ham analog değeri verir.                  |
| `getValuePercentage()` | Düğmenin konumunu yüzde (%) olarak verir. |

***

## 4. Sık Yapılan Hatalar

| Belirti              | Olası neden                                          | Çözüm                                            |
| -------------------- | ---------------------------------------------------- | ------------------------------------------------ |
| Derleme hatası `E01` | Modül analog olmayan bir kapıya tanımlandı           | `DOOR3` ya da `DOOR4` kullan                     |
| Modül çalışmıyor     | Kablo yanlış kapıya takılı ya da koddaki kapı farklı | Kabloyu ve koddaki `DOORn` ifadesini karşılaştır |

Daha fazla çözüm için [Sorun Giderme](../../moto/sorun-giderme.md) sayfasına bak.

***

## Sonraki Adım

Diğer modülleri keşfetmek için [Modüllerin Kullanımı](led-modulu-nedir-nasil-kullanilir.md) bölümüne, hangi modülün hangi kapıya takıldığını görmek için [Kart Şeması](../../moto/nedir/pinoo-moto-kart-semasi.md) sayfasına bak.

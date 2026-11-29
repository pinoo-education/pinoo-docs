# Işık Şiddeti Sensörü Nedir? Nasıl Kullanılır?

Işık Şiddeti Sensörü (LDR - Light Dependent Resistor), üzerine düşen ışık miktarına (lüks değerine) bağlı olarak direnç değeri değişen ve bu sayede ortamın aydınlık veya karanlık olduğunu algılayan analog bir giriş sensörüdür. Akıllı sokak lambası projelerinde, gece-gündüz algılayıcı devrelerde veya ışık takip eden güneş paneli sistemlerinde sıkça tercih edilir.

!!! info "Bilgi"

    **Takılabileceği kapılar:** Kapı 3, Kapı 4 (analog). Kapıların haritasını [Pinoo Moto Kart Şeması](../../moto/nedir/pinoo-moto-kart-semasi.md) sayfasında görebilirsin.

![Işık şiddeti (LDR) sensörü, Pinoo modül tablosunda öne çıkarılmış](../assets/moto-modul-isik-siddeti-sensoru.jpg)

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
    RJ11_Kablo --> Modul["Işık Şiddeti (LDR) Sensörü"]
```

***

## 2. Pinoo SDK ile Kullanım (Arduino C++)

Aşağıdaki kod, bu modülün **Pinoo SDK** kullanılarak hazırlanmış örneğidir. Örnekte modül **Kapı 3**'e bağlanmıştır. Arduino IDE'de **Dosya > Örnekler > Pinoo Modules > Pinoo\_Moto > Ldr** yolundan da açabilirsin.

```cpp
/**
 * @file Ldr.ino
 * @brief Bilingual (TR/EN) example for Pinoo Ldr light sensor module.
 * 
 * Bu örnek Door 3'e bağlı Işık (LDR) Sensörü modülünün kullanımını gösterir.
 * This example demonstrates usage of Light (LDR) Sensor module connected to Door 3.
 */

#include <Pinoo.h>

// Door 3'e bağlı Işık Sensörü / Light Sensor connected to Door 3 (Analog)
Pinoo_Ldr ldr(DOOR3);

void setup() {
  Serial.begin(9600);
  ldr.begin(); // LDR'yi başlat / Initialize LDR
}

void loop() {
  // Işık seviyesini oku / Read raw and percentage light levels
  int raw = ldr.readValue();
  int percent = ldr.getLightPercentage();

  // Değerleri seri port ekrana yazdır / Print values to Serial monitor
  Serial.print("Isik / Light: ");
  Serial.print(raw);
  Serial.print(" (");
  Serial.print(percent);
  Serial.println("%)");

  delay(500);
}
```

### Ne göreceksin?

Seri monitörde yarım saniyede bir `Isik / Light: ham değer (yüzde%)` yazar. Sensörü elinle kapatınca değer değişir.

***

## 3. Kullanılan Fonksiyonlar

| Fonksiyon              | Ne yapar?                               |
| ---------------------- | --------------------------------------- |
| `begin()`              | Sensör pinini hazırlar.                 |
| `readValue()`          | Ham analog değeri verir.                |
| `getLightPercentage()` | Işık seviyesini yüzde (%) olarak verir. |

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

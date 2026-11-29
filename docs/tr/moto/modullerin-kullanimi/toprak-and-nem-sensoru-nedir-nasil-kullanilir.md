# Toprak & Nem Sensörü Nedir? Nasıl Kullanılır?

Toprak Nem Sensörü (Soil Moisture Sensor), toprak içerisindeki su miktarını (nem seviyesini) ölçmek amacıyla kullanılan analog bir giriş sensörüdür. Sensörün iki probu toprakta bulunan suyun direncini ölçer. Akıllı sulama sistemlerinde, çiçek saksısı takip projelerinde ve tarım otomasyonlarında yaygın olarak tercih edilir.

!!! info "Bilgi"

    **Takılabileceği kapılar:** Kapı 3, Kapı 4 (analog). Kapıların haritasını [Pinoo Moto Kart Şeması](../../moto/nedir/pinoo-moto-kart-semasi.md) sayfasında görebilirsin.

![Toprak nem sensörü, Pinoo modül tablosunda öne çıkarılmış](../assets/moto-modul-toprak-nem-sensoru.jpg)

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
    RJ11_Kablo --> Modul["Toprak ve Nem Sensörü"]
```

***

## 2. Pinoo SDK ile Kullanım (Arduino C++)

Aşağıdaki kod, bu modülün **Pinoo SDK** kullanılarak hazırlanmış örneğidir. Örnekte modül **Kapı 3**'e bağlanmıştır. Arduino IDE'de **Dosya > Örnekler > Pinoo Modules > Pinoo\_Moto > SoilMoisture** yolundan da açabilirsin.

```cpp
/**
 * @file SoilMoisture.ino
 * @brief Bilingual (TR/EN) example for Pinoo Soil Moisture Sensor module.
 * 
 * Bu örnek Door 3'e bağlı Toprak Nem Sensörü modülünün kullanımını gösterir.
 * This example demonstrates usage of Soil Moisture Sensor module connected to Door 3.
 */

#include <Pinoo.h>

// Door 3'e bağlı Toprak Nem Sensörü / Soil Moisture Sensor connected to Door 3 (Analog)
Pinoo_SoilMoisture soilSensor(DOOR3);

void setup() {
  Serial.begin(9600);
  soilSensor.begin(); // Sensörü başlat / Initialize sensor
}

void loop() {
  // Toprak nem seviyesini oku / Read raw and percentage moisture levels
  int raw = soilSensor.readValue();
  int percent = soilSensor.getMoisturePercentage();

  // Değerleri seri port ekrana yazdır / Print values to Serial monitor
  Serial.print("Nem / Moisture: ");
  Serial.print(raw);
  Serial.print(" (");
  Serial.print(percent);
  Serial.println("%)");

  delay(500);
}
```

### Ne göreceksin?

Seri monitörde yarım saniyede bir `Nem / Moisture: ham değer (yüzde%)` yazar. Probu ıslak toprağa batırınca değer değişir.

***

## 3. Kullanılan Fonksiyonlar

| Fonksiyon                 | Ne yapar?                    |
| ------------------------- | ---------------------------- |
| `begin()`                 | Sensör pinini hazırlar.      |
| `readValue()`             | Ham analog değeri verir.     |
| `getMoisturePercentage()` | Nemi yüzde (%) olarak verir. |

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

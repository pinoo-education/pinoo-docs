# Su Seviye Sensörü Nedir? Nasıl Kullanılır?

Su Seviye Sensörü (Water Level Sensor), üzerinde yer alan paralel bakır hatlar sayesinde suya temas ettiğinde oluşan direnç değişimini ölçen analog bir giriş sensörüdür. Yağmur alarmı projelerinde, su deposu doluluk kontrollerinde veya akıllı tarım sulama sistemlerinde suyun yüksekliğini tespit etmek için kullanılır.

!!! info "Bilgi"

    **Takılabileceği kapılar:** Kapı 3, Kapı 4 (analog). Kapıların haritasını [Pinoo Moto Kart Şeması](../../moto/nedir/pinoo-moto-kart-semasi.md) sayfasında görebilirsin.

![Su seviye sensörü, Pinoo modül tablosunda öne çıkarılmış](../assets/moto-modul-su-seviye-sensoru.jpg)

***

## 1. Bağlantı ve Pin Yapısı

Bu modül Pinoo Moto üzerinde uygun özelliklere sahip bir kapıya (door) bağlanmalıdır.

| Kart Modeli    | Kullanılabilecek Kapılar (Doors) |
| -------------- | -------------------------------- |
| **Pinoo Moto** | Kapı 3, Kapı 4                   |

!!! warning "Dikkat"

    Sensörün elektronik kısmını suya batırma, yalnızca bakır hatlı alt kısmı suya temas etmelidir.

### Bağlantı Diyagramı

```mermaid
graph LR
    PinooCard["Pinoo Moto Kartı"] -->|"Kapı 3 (Kırmızı-Sarı) veya Kapı 4 (Kırmızı-Beyaz)"| RJ11_Kablo["RJ11 Bağlantı Kablosu"]
    RJ11_Kablo --> Modul["Su Seviye Sensörü"]
```

***

## 2. Pinoo SDK ile Kullanım (Arduino C++)

Aşağıdaki kod, bu modülün **Pinoo SDK** kullanılarak hazırlanmış örneğidir. Örnekte modül **Kapı 3**'e bağlanmıştır. Arduino IDE'de **Dosya > Örnekler > Pinoo Modules > Pinoo\_Moto > WaterSensor** yolundan da açabilirsin.

```cpp
/**
 * @file WaterSensor.ino
 * @brief Bilingual (TR/EN) example for Pinoo Water Sensor module.
 * 
 * Bu örnek Door 3'e bağlı Su Seviyesi Sensörü modülünün kullanımını gösterir.
 * This example demonstrates usage of Water Level Sensor module connected to Door 3.
 */

#include <Pinoo.h>

// Door 3'e bağlı Su Seviyesi Sensörü / Water Level Sensor connected to Door 3 (Analog)
Pinoo_WaterSensor waterSensor(DOOR3);

void setup() {
  Serial.begin(9600);
  waterSensor.begin(); // Sensörü başlat / Initialize sensor
}

void loop() {
  // Su seviyesi analog değerini oku / Read raw analog water level value
  int level = waterSensor.readValue();

  // Değeri seri port ekrana yazdır / Print value to Serial monitor
  Serial.print("Su Seviyesi / Water Level: ");
  Serial.println(level);

  delay(200);
}
```

### Ne göreceksin?

Seri monitörde `Su Seviyesi / Water Level: değer` yazar. Sensörü suya daldırdıkça değer değişir.

***

## 3. Kullanılan Fonksiyonlar

| Fonksiyon     | Ne yapar?                                                                        |
| ------------- | -------------------------------------------------------------------------------- |
| `begin()`     | Sensör pinini hazırlar.                                                          |
| `readValue()` | Ham analog değeri verir. Sensörün suya daldırılan kısmı büyüdükçe değer değişir. |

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

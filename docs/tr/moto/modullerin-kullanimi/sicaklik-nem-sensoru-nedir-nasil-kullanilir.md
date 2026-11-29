# Sıcaklık-Nem Sensörü Nedir? Nasıl Kullanılır?

Sıcaklık-nem sensörü (DHT11), ortamın sıcaklığını (°C) ve bağıl nemini (%) ölçen dijital bir giriş modülüdür. Tek modülle iki farklı bilgi alırsın. Hava istasyonu, akıllı sera ve oda iklim takibi gibi projelerde kullanılır.

!!! info "Bilgi"

    **Takılabileceği kapılar:** Kapı 1, Kapı 2 (dijital). Kapıların haritasını [Pinoo Moto Kart Şeması](../../moto/nedir/pinoo-moto-kart-semasi.md) sayfasında görebilirsin.

![Sıcaklık-Nem sensörü, Pinoo modül tablosunda öne çıkarılmış](../assets/moto-modul-sicaklik-nem-sensoru.jpg)

***

## 1. Bağlantı ve Pin Yapısı

Bu modül Pinoo Moto üzerinde uygun özelliklere sahip bir kapıya (door) bağlanmalıdır.

| Kart Modeli    | Kullanılabilecek Kapılar (Doors) |
| -------------- | -------------------------------- |
| **Pinoo Moto** | Kapı 1, Kapı 2                   |

!!! warning "Dikkat"

    DHT11 sensörü en sık iki saniyede bir ölçüm verebilir. Kodda `delay(2000)` kullanmanın nedeni budur.

### Bağlantı Diyagramı

```mermaid
graph LR
    PinooCard["Pinoo Moto Kartı"] -->|"Kapı 1 veya Kapı 2 (Mor-Yeşil)"| RJ11_Kablo["RJ11 Bağlantı Kablosu"]
    RJ11_Kablo --> Modul["Sıcaklık ve Nem Sensörü"]
```

***

## 2. Pinoo SDK ile Kullanım (Arduino C++)

Aşağıdaki kod, bu modülün **Pinoo SDK** kullanılarak hazırlanmış örneğidir. Örnekte modül **Kapı 1**'e bağlanmıştır. Arduino IDE'de **Dosya > Örnekler > Pinoo Modules > Pinoo\_Moto > TempHumidity** yolundan da açabilirsin.

```cpp
/**
 * @file TempHumidity.ino
 * @brief Bilingual (TR/EN) example for Pinoo Temperature & Humidity Sensor.
 * 
 * Bu örnek Door 1'e bağlı Sıcaklık-Nem (DHT11) Sensörü modülünün kullanımını gösterir.
 * This example demonstrates usage of Temp-Humidity (DHT11) Sensor module connected to Door 1.
 */

#include <Pinoo.h>

// Door 1'e bağlı Sıcaklık-Nem Sensörü / DHT11 connected to Door 1 (Digital)
Pinoo_TempHumidity dht(DOOR1);

void setup() {
  Serial.begin(9600);
  dht.begin(); // DHT11'i başlat / Initialize sensor
}

void loop() {
  // Ölçüm yap / Perform reading
  if (dht.read()) {
    float temp = dht.getTemperature();
    float hum = dht.getHumidity();

    Serial.print("Sicaklik / Temp: ");
    Serial.print(temp);
    Serial.print(" *C | Nem / Humidity: ");
    Serial.print(hum);
    Serial.println("%");
  } else {
    Serial.println("Sensor okunamadi / Sensor read failed");
  }

  delay(2000); // En az 2 saniye bekletilmeli / Wait at least 2 seconds
}
```

### Ne göreceksin?

Seri monitörde iki saniyede bir `Sicaklik / Temp: .. *C | Nem / Humidity: ..%` yazar. Ölçüm başarısız olursa `Sensor okunamadi / Sensor read failed` görürsün.

***

## 3. Kullanılan Fonksiyonlar

| Fonksiyon          | Ne yapar?                              |
| ------------------ | -------------------------------------- |
| `begin()`          | Sensörü hazırlar.                      |
| `read()`           | Ölçüm yapar. Başarılıysa `true` döner. |
| `getTemperature()` | Son ölçümün sıcaklığını (°C) verir.    |
| `getHumidity()`    | Son ölçümün nemini (%) verir.          |

***

## 4. Sık Yapılan Hatalar

| Belirti                    | Olası neden                                               | Çözüm                                                      |
| -------------------------- | --------------------------------------------------------- | ---------------------------------------------------------- |
| Derleme hatası `E13`       | Modül dijital olmayan bir kapıya tanımlandı               | `DOOR1` ya da `DOOR2` kullan                               |
| Modül çalışmıyor           | Kablo yanlış kapıya takılı ya da koddaki kapı farklı      | Kabloyu ve koddaki `DOORn` ifadesini karşılaştır           |
| `Sensor okunamadi` yazıyor | Sensör bağlantısı gevşek ya da ölçümler çok sık yapılıyor | Kabloyu kontrol et, ölçümler arasında en az 2 saniye bekle |

Daha fazla çözüm için [Sorun Giderme](../../moto/sorun-giderme.md) sayfasına bak.

***

## Sonraki Adım

Diğer modülleri keşfetmek için [Modüllerin Kullanımı](led-modulu-nedir-nasil-kullanilir.md) bölümüne, hangi modülün hangi kapıya takıldığını görmek için [Kart Şeması](../../moto/nedir/pinoo-moto-kart-semasi.md) sayfasına bak.

---
icon: material/thermometer
---

# Sıcaklık-Nem Sensörü Nedir? Nasıl Kullanılır?

Sıcaklık-nem sensörü (DHT11), ortamın sıcaklığını (°C) ve bağıl nemini (%) ölçen dijital bir giriş modülüdür. Tek modülle iki farklı bilgi alırsın. Hava istasyonu, akıllı sera ve oda iklim takibi gibi projelerde kullanılır.

!!! info "Bilgi"

    **Takılabileceği kapılar:** Kapı 1, 2, 3, 4, 6, 7, 8 (dijital). Kapıların haritasını [Pinoo ESP32 Kart Şeması](../basics/board-map.md) sayfasında görebilirsin.

![Sıcaklık-Nem Sensörü, Pinoo modül tablosunda öne çıkarılmış](../assets/modul-sicaklik-nem-sensoru.jpg)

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
    RJ11_Kablo --> Modul["Sıcaklık-Nem Sensörü"]
```

***

## 2. Pinoo SDK ile Kullanım (Arduino C++)

Aşağıdaki kod, bu modülün **Pinoo SDK** kullanılarak hazırlanmış örneğidir. Örnekte modül **Kapı 3**'e bağlanmıştır. Arduino IDE'de **Dosya > Örnekler > Pinoo Modules > Pinoo\_ESP32 > TempHumidity** yolundan da açabilirsin.

```cpp
/**
 * @file TempHumidity.ino
 * @brief Pinoo ESP32 Shield — Sıcaklık ve Nem (DHT) Sensörü örneği.
 *
 * Bu örnek Port 3'e bağlı olan Sıcaklık ve Nem (DHT11/DHT22) sensöründen 
 * ortamın sıcaklık (°C) ve nem (%) değerlerini okumayı gösterir.
 *
 * UYARI: DHT sensörleri donanımsal çift yönlü dijital haberleşme yapar.
 * Port 3 (D18/D19) bu işlem için uygundur.
 *
 * Bilingual (TR/EN) DHT Temp/Humidity Sensor example for Pinoo ESP32 Shield.
 */

#include <Pinoo.h>

#if !defined(ARDUINO_ARCH_ESP32)
  #error "Bu ornek yalnizca Pinoo ESP32 Shield icin gecerlidir. / This example is only for Pinoo ESP32 Shield."
#endif

// Port 3 üzerinde Sıcaklık-Nem Sensörü / Temp-Humidity sensor on Port 3 (D18)
Pinoo_TempHumidity dht(DOOR3);

void setup() {
  Serial.begin(115200);
  dht.begin(); // Sensörü başlat / Initialize sensor
}

void loop() {
  // Sensör verilerini oku / Read sensor values
  if (dht.read()) {
    float sicaklik = dht.getTemperature();
    float nem = dht.getHumidity();

    Serial.print("Sıcaklık / Temp: ");
    Serial.print(sicaklik);
    Serial.print(" *C | Nem / Humidity: ");
    Serial.print(nem);
    Serial.println(" %");
  } else {
    Serial.println("DHT okuma hatası! / DHT reading failed!");
  }

  delay(2000);
}
```

### Ne göreceksin?

Seri monitörde (115200 baud) iki saniyede bir sıcaklık (°C) ve nem (%) yazar. Ölçüm başarısız olursa `DHT okuma hatası! / DHT reading failed!` görürsün.

***

## 3. Kullanılan Fonksiyonlar

| Fonksiyon | Ne yapar? |
| --- | --- |
| `begin()` | Sensörü hazırlar. |
| `read()` | Ölçüm yapar. Başarılıysa `true` döner. |
| `getTemperature()` | Son ölçümün sıcaklığını (°C) verir. |
| `getHumidity()` | Son ölçümün nemini (%) verir. |

***

## 4. Sık Yapılan Hatalar

| Belirti | Olası neden | Çözüm |
| --- | --- | --- |
| Derleme hatası `E13` | Modül dijital olmayan bir kapıya tanımlandı (Kapı 5, 9 ya da 10) | `DOOR1`, `DOOR2`, `DOOR3`, `DOOR4`, `DOOR6`, `DOOR7` ya da `DOOR8` kullan |
| Modül çalışmıyor | Kablo yanlış kapıya takılı ya da koddaki kapı farklı | Kabloyu ve koddaki `DOORn` ifadesini karşılaştır |
| `DHT okuma hatası!` yazıyor | Sensör bağlantısı gevşek ya da ölçümler çok sık yapılıyor | Kabloyu kontrol et, ölçümler arasında en az 2 saniye bekle |

***

## Sonraki Adım

Diğer modülleri keşfetmek için [Modüllerin Kullanımı](led.md) bölümüne, hangi modülün hangi kapıya takıldığını görmek için [Kart Şeması](../basics/board-map.md) sayfasına bak.


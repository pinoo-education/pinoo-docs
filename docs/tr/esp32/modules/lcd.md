---
icon: material/monitor
---

# LCD Ekran Nedir? Nasıl Kullanılır?

I2C 1602 LCD Ekran modülü, projelerimizde verileri (sensör değerleri, durum mesajları, sayaçlar vb.) ekranda karakter olarak yazdırmak için kullandığımız görsel bir çıkış ünitesidir. Satır başına 16 karakter olmak üzere toplam 2 satır (16x2) görüntüleme alanına sahiptir.

!!! info "Bilgi"

    **Takılabileceği kapılar:** Kapı 10 (I2C). Kapıların haritasını [Pinoo ESP32 Kart Şeması](../basics/board-map.md) sayfasında görebilirsin.

![LCD Ekran, Pinoo modül tablosunda öne çıkarılmış](../assets/modul-lcd-ekran.jpg)

***

## 1. Bağlantı ve Pin Yapısı

Bu modül Pinoo ESP32 üzerinde uygun özelliklere sahip bir kapıya (door) bağlanmalıdır.

| Kart Modeli | Kullanılabilecek Kapılar (Doors) |
| --- | --- |
| **Pinoo ESP32** | Kapı 10 |

!!! warning "Dikkat"

    LCD ekran I2C hattını kullanır ve yalnızca **Kapı 10**'a takılır. Ekranın varsayılan adresi 0x27'dir. Adres farklıysa `Pinoo_Lcd lcd(DOOR10, adres);` yaz.

### Bağlantı Diyagramı

```mermaid
graph LR
    PinooCard["Pinoo ESP32 Kartı"] -->|"Kapı 10 (I2C)"| RJ11_Kablo["RJ11 Bağlantı Kablosu"]
    RJ11_Kablo --> Modul["LCD Ekran"]
```

***

## 2. Pinoo SDK ile Kullanım (Arduino C++)

Aşağıdaki kod, bu modülün **Pinoo SDK** kullanılarak hazırlanmış örneğidir. Örnekte modül **Kapı 10**'a bağlanmıştır. Arduino IDE'de **Dosya > Örnekler > Pinoo Modules > Pinoo\_ESP32 > Lcd** yolundan da açabilirsin.

```cpp
/**
 * @file Lcd.ino
 * @brief Pinoo ESP32 Shield — I2C LCD Ekran kullanım örneği.
 *
 * Bu örnek Port 10 (donanımsal I2C portu) üzerine bağlı I2C LCD ekranın 
 * kullanımını gösterir.
 *
 * I2C Pin Mimarisi / I2C Pin Layout:
 *   SDA → D21
 *   SCL → D22
 *
 * Bilingual (TR/EN) I2C LCD Screen example for Pinoo ESP32 Shield.
 */

#include <Pinoo.h>

#if !defined(ARDUINO_ARCH_ESP32)
  #error "Bu ornek yalnizca Pinoo ESP32 Shield icin gecerlidir. / This example is only for Pinoo ESP32 Shield."
#endif

// Port 10 üzerinde I2C LCD ekran (I2C adresi genelde 0x27 veya 0x3F olur)
// I2C LCD display on Port 10 (usually address 0x27 or 0x3F)
Pinoo_Lcd lcd(DOOR10);

void setup() {
  lcd.begin(); // LCD'yi başlat / Initialize LCD
  
  lcd.print("Pinoo ESP32!"); // İlk satıra yazı yaz / Print to first row
  lcd.setCursor(0, 1);
  lcd.print("I2C LCD Hazir"); // İkinci satıra yazı yaz / Print to second row
  delay(2000);
}

void loop() {
  // Ekrandaki belirli bir alanı temizleyip saniye sayacı yazdırıyoruz
  // Print running seconds counter on LCD screen
  lcd.setCursor(0, 1);
  lcd.print("                ");  // 2. satırı temizle / clear row 2
  lcd.setCursor(0, 1);
  lcd.print("Seconds: ");
  lcd.print(millis() / 1000);
  delay(500);
}
```

### Ne göreceksin?

Ekranın ilk satırında `Pinoo ESP32!`, ikinci satırında `I2C LCD Hazir` yazar. İki saniye sonra ikinci satırda kartın açılışından beri geçen saniye sayılmaya başlar.

***

## 3. Kullanılan Fonksiyonlar

| Fonksiyon | Ne yapar? |
| --- | --- |
| `begin()` | Ekranı başlatır. |
| `backlight() / noBacklight()` | Arka ışığı açar / kapatır. |
| `clear()` | Ekranı temizler. |
| `home()` | İmleci sol üst köşeye getirir. |
| `setCursor(sütun, satır)` | İmleci belirtilen konuma taşır (sütun 0-15, satır 0-1). |
| `print(metin) / print(sayı)` | Ekrana yazı ya da sayı yazar. |

***

## 4. Sık Yapılan Hatalar

| Belirti | Olası neden | Çözüm |
| --- | --- | --- |
| Derleme hatası `E03` | LCD ekran I2C kapısına tanımlanmadı | `DOOR10` kullan |
| Modül çalışmıyor | Kablo yanlış kapıya takılı ya da koddaki kapı farklı | Kabloyu ve koddaki `DOORn` ifadesini karşılaştır |
| Ekran boş ya da sadece kutucuklar var | Arka ışık kapalı ya da I2C adresi farklı | `setup()` içine `lcd.backlight();` ekle. Adres 0x27 değilse `Pinoo_Lcd lcd(DOOR10, adres)` yaz |

***

## Sonraki Adım

Diğer modülleri keşfetmek için [Modüllerin Kullanımı](led.md) bölümüne, hangi modülün hangi kapıya takıldığını görmek için [Kart Şeması](../basics/board-map.md) sayfasına bak.


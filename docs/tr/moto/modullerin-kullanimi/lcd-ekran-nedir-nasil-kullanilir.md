# LCD Ekran Nedir? Nasıl Kullanılır?

I2C 1602 LCD Ekran modülü, projelerimizde verileri (sensör değerleri, durum mesajları, sayaçlar vb.) ekranda karakter olarak yazdırmak için kullandığımız görsel bir çıkış ünitesidir. Satır başına 16 karakter olmak üzere toplam 2 satır (16x2) görüntüleme alanına sahiptir.

!!! info "Bilgi"

    **Takılabileceği kapılar:** Kapı 4 (I2C). Kapıların haritasını [Pinoo Moto Kart Şeması](../../moto/nedir/pinoo-moto-kart-semasi.md) sayfasında görebilirsin.

![LCD ekran, Pinoo modül tablosunda öne çıkarılmış](../assets/moto-modul-lcd-ekran.jpg)

***

## 1. Bağlantı ve Pin Yapısı

Bu modül Pinoo Moto üzerinde uygun özelliklere sahip bir kapıya (door) bağlanmalıdır.

| Kart Modeli    | Kullanılabilecek Kapılar (Doors) |
| -------------- | -------------------------------- |
| **Pinoo Moto** | Kapı 4                           |

!!! warning "Dikkat"

    LCD ekran I2C hattını kullanır. Pinoo Moto'nun motor sürücüsü de aynı hattı kullanır (sürücü adresi 0x40, LCD varsayılan adresi 0x27), bu yüzden ikisi aynı anda çalışabilir. Pinoo Moto'da yapılan testte motorlar çalışırken LCD bozulmadı. Ekranın adresi farklıysa `Pinoo_Lcd lcd(DOOR4, adres);` yaz.

### Bağlantı Diyagramı

```mermaid
graph LR
    PinooCard["Pinoo Moto Kartı"] -->|"Kapı 4 (Kırmızı-Beyaz)"| RJ11_Kablo["RJ11 Bağlantı Kablosu"]
    RJ11_Kablo --> Modul["LCD Ekran Modülü"]
```

***

## 2. Pinoo SDK ile Kullanım (Arduino C++)

Aşağıdaki kod, bu modülün **Pinoo SDK** kullanılarak hazırlanmış örneğidir. Örnekte modül **Kapı 4**'e bağlanmıştır. Arduino IDE'de **Dosya > Örnekler > Pinoo Modules > Pinoo\_Moto > Lcd** yolundan da açabilirsin.

```cpp
/**
 * @file Lcd.ino
 * @brief Bilingual (TR/EN) example for Pinoo LCD Screen module.
 * 
 * Bu örnek Door 4'e bağlı I2C LCD Ekran modülünün kullanımını gösterir.
 * This example demonstrates usage of I2C LCD Screen module connected to Door 4.
 */

#include <Pinoo.h>

// Door 4'e bağlı I2C LCD ekran / I2C LCD screen connected to Door 4 (Hardware I2C)
Pinoo_Lcd lcd(DOOR4);

void setup() {
  lcd.begin(); // Ekranı başlat / Initialize LCD
  
  // Arka ışığı aç / Turn on backlight
  lcd.backlight();

  // Ekranı temizle / Clear screen
  lcd.clear();

  // Yazı yazdır / Print text
  lcd.print("Pinoo Robotics!");
  
  // Kursörü 2. satıra getir (Sütun 0, Satır 1)
  // Move cursor to 2nd row (Column 0, Row 1)
  lcd.setCursor(0, 1);
  lcd.print("I2C LCD Screen");
}

void loop() {
  // Dongude yapilacak bir sey yok / Nothing to repeat in loop
}
```

### Ne göreceksin?

Ekranın ilk satırında `Pinoo Robotics!`, ikinci satırında `I2C LCD Screen` yazar.

***

## 3. Kullanılan Fonksiyonlar

| Fonksiyon                     | Ne yapar?                                               |
| ----------------------------- | ------------------------------------------------------- |
| `begin()`                     | Ekranı başlatır.                                        |
| `backlight() / noBacklight()` | Arka ışığı açar / kapatır.                              |
| `clear()`                     | Ekranı temizler.                                        |
| `home()`                      | İmleci sol üst köşeye getirir.                          |
| `setCursor(sütun, satır)`     | İmleci belirtilen konuma taşır (sütun 0-15, satır 0-1). |
| `print(metin) / print(sayı)`  | Ekrana yazı ya da sayı yazar.                           |

***

## 4. Sık Yapılan Hatalar

| Belirti                               | Olası neden                                          | Çözüm                                                                                                 |
| ------------------------------------- | ---------------------------------------------------- | ----------------------------------------------------------------------------------------------------- |
| Derleme hatası `E03`                  | LCD ekran I2C kapısına tanımlanmadı                  | `DOOR4` kullan                                                                                        |
| Modül çalışmıyor                      | Kablo yanlış kapıya takılı ya da koddaki kapı farklı | Kabloyu ve koddaki `DOORn` ifadesini karşılaştır                                                      |
| Ekran boş ya da sadece kutucuklar var | `backlight()` çağrılmamış ya da I2C adresi farklı    | `lcd.backlight()` satırını `setup()` içine ekle. Adres 0x27 değilse `Pinoo_Lcd lcd(DOOR4, adres)` yaz |

Daha fazla çözüm için [Sorun Giderme](../../moto/sorun-giderme.md) sayfasına bak.

***

## Sonraki Adım

Diğer modülleri keşfetmek için [Modüllerin Kullanımı](led-modulu-nedir-nasil-kullanilir.md) bölümüne, hangi modülün hangi kapıya takıldığını görmek için [Kart Şeması](../../moto/nedir/pinoo-moto-kart-semasi.md) sayfasına bak.

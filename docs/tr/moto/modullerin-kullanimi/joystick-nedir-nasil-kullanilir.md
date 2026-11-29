# Joystick Nedir? Nasıl Kullanılır?

Joystick modülü, genellikle iki boyutlu hareket kontrolü (X ve Y eksenlerinde) sağlamak için kullanılan analog bir giriş modülüdür. İçerisinde X ve Y yönündeki hareketleri ölçen iki adet potansiyometre barındırır. Robot projelerinde yön kontrolü sağlamak, kameraları yönlendirmek veya basit ekranlı oyunları oynamak amacıyla kullanılır.

!!! info "Bilgi"

    **Takılabileceği kapılar:** Kapı 3, Kapı 4 (analog). Kapıların haritasını [Pinoo Moto Kart Şeması](../../moto/nedir/pinoo-moto-kart-semasi.md) sayfasında görebilirsin.

![Joystick, Pinoo modül tablosunda öne çıkarılmış](../assets/moto-modul-joystick.jpg)

***

## 1. Bağlantı ve Pin Yapısı

Bu modül Pinoo Moto üzerinde uygun özelliklere sahip bir kapıya (door) bağlanmalıdır.

| Kart Modeli    | Kullanılabilecek Kapılar (Doors) |
| -------------- | -------------------------------- |
| **Pinoo Moto** | Kapı 3, Kapı 4                   |

!!! warning "Dikkat"

    Joystick iki analog pin kullanır (X ekseni kapının pin4'ü, Y ekseni pin2'si). Bu yüzden yalnızca **Kapı 3** ya da **Kapı 4**'e takılır.

### Bağlantı Diyagramı

```mermaid
graph LR
    PinooCard["Pinoo Moto Kartı"] -->|"Kapı 3 (Kırmızı-Sarı) veya Kapı 4 (Kırmızı-Beyaz)"| RJ11_Kablo["RJ11 Bağlantı Kablosu"]
    RJ11_Kablo --> Modul["Joystick Modülü"]
```

***

## 2. Pinoo SDK ile Kullanım (Arduino C++)

Aşağıdaki kod, bu modülün **Pinoo SDK** kullanılarak hazırlanmış örneğidir. Örnekte modül **Kapı 3**'e bağlanmıştır. Arduino IDE'de **Dosya > Örnekler > Pinoo Modules > Pinoo\_Moto > Joystick** yolundan da açabilirsin.

```cpp
/**
 * @file Joystick.ino
 * @brief Bilingual (TR/EN) example for Pinoo Joystick module.
 * 
 * Bu örnek Door 3'e bağlı Joystick modülünün kullanımını gösterir.
 * This example demonstrates usage of Joystick module connected to Door 3.
 */

#include <Pinoo.h>

// Door 3'e bağlı Joystick / Joystick connected to Door 3 (Dual Analog)
Pinoo_Joystick joystick(DOOR3);

void setup() {
  Serial.begin(9600);
  joystick.begin(); // Joystick'i başlat / Initialize Joystick
}

void loop() {
  // X ve Y eksen değerlerini oku / Read X and Y values
  int xVal = joystick.getX();
  int yVal = joystick.getY();

  // Değerleri seri port ekranına yazdır / Print to Serial monitor
  Serial.print("Joystick X: ");
  Serial.print(xVal);
  Serial.print(" | Y: ");
  Serial.println(yVal);

  delay(200);
}
```

### Ne göreceksin?

Seri monitörde `Joystick X: .. | Y: ..` yazar. Çubuğu hareket ettirdikçe değerler değişir.

***

## 3. Kullanılan Fonksiyonlar

| Fonksiyon           | Ne yapar?                                            |
| ------------------- | ---------------------------------------------------- |
| `begin()`           | Joystick pinlerini hazırlar.                         |
| `getX() / getY()`   | X ve Y eksenindeki konumu verir.                     |
| `isButtonPressed()` | Joystick'in ortasındaki tuşa basılıysa `true` döner. |

***

## 4. Sık Yapılan Hatalar

| Belirti              | Olası neden                                          | Çözüm                                            |
| -------------------- | ---------------------------------------------------- | ------------------------------------------------ |
| Derleme hatası `E04` | Joystick iki analog girişli kapı istiyor             | `DOOR3` ya da `DOOR4` kullan                     |
| Modül çalışmıyor     | Kablo yanlış kapıya takılı ya da koddaki kapı farklı | Kabloyu ve koddaki `DOORn` ifadesini karşılaştır |

Daha fazla çözüm için [Sorun Giderme](../../moto/sorun-giderme.md) sayfasına bak.

***

## Sonraki Adım

Diğer modülleri keşfetmek için [Modüllerin Kullanımı](led-modulu-nedir-nasil-kullanilir.md) bölümüne, hangi modülün hangi kapıya takıldığını görmek için [Kart Şeması](../../moto/nedir/pinoo-moto-kart-semasi.md) sayfasına bak.

---
icon: material/gamepad-variant
---

# Joystick Nedir? Nasıl Kullanılır?

Joystick modülü, genellikle iki boyutlu hareket kontrolü (X ve Y eksenlerinde) sağlamak için kullanılan analog bir giriş modülüdür. İçerisinde X ve Y yönündeki hareketleri ölçen iki adet potansiyometre barındırır. Robot projelerinde yön kontrolü sağlamak, kameraları yönlendirmek veya basit ekranlı oyunları oynamak amacıyla kullanılır.

!!! info "Bilgi"

    **Takılabileceği kapılar:** Kapı 5, 6, 7, 8, 9 (iki analog). Kapıların haritasını [Pinoo ESP32 Kart Şeması](../basics/board-map.md) sayfasında görebilirsin.

![Joystick, Pinoo modül tablosunda öne çıkarılmış](../assets/modul-joystick.jpg)

***

## 1. Bağlantı ve Pin Yapısı

Bu modül Pinoo ESP32 üzerinde uygun özelliklere sahip bir kapıya (door) bağlanmalıdır.

| Kart Modeli | Kullanılabilecek Kapılar (Doors) |
| --- | --- |
| **Pinoo ESP32** | Kapı 5, 6, 7, 8, 9 |

!!! warning "Dikkat"

    Bu modül iki analog sinyal kullanır (kapının pin4'ü ve pin2'si). Wi-Fi açıkken **Kapı 6 ve Kapı 7**'den analog okuma yapılamaz (ADC2). İnternete bağlı projelerde **Kapı 5, 8 ya da 9**'u kullan.

### Bağlantı Diyagramı

```mermaid
graph LR
    PinooCard["Pinoo ESP32 Kartı"] -->|"Analog kapı (5, 6, 7, 8, 9)"| RJ11_Kablo["RJ11 Bağlantı Kablosu"]
    RJ11_Kablo --> Modul["Joystick"]
```

***

## 2. Pinoo SDK ile Kullanım (Arduino C++)

Aşağıdaki kod, bu modülün **Pinoo SDK** kullanılarak hazırlanmış örneğidir. Örnekte modül **Kapı 7**'ye bağlanmıştır. Arduino IDE'de **Dosya > Örnekler > Pinoo Modules > Pinoo\_ESP32 > Joystick** yolundan da açabilirsin.

```cpp
/**
 * @file Joystick.ino
 * @brief Pinoo ESP32 Shield — Joystick modülü kullanım örneği.
 *
 * Bu örnek Port 7'ye bağlı Joystick modülünün X ve Y eksen analog 
 * değerlerini okumayı gösterir.
 *
 * UYARI: Joystick modülü çift analog okuma gerektirir. Port 7 (D25/D26)
 * her iki pinde de ADC (analog giriş) desteği sunar.
 *
 * Bilingual (TR/EN) Joystick module example for Pinoo ESP32 Shield.
 */

#include <Pinoo.h>

#if !defined(ARDUINO_ARCH_ESP32)
  #error "Bu ornek yalnizca Pinoo ESP32 Shield icin gecerlidir. / This example is only for Pinoo ESP32 Shield."
#endif

// Port 7 üzerinde Joystick / Joystick on Port 7 (X = D25, Y = D26)
Pinoo_Joystick joystick(DOOR7);

void setup() {
  Serial.begin(115200);
  joystick.begin(); // Joystick'i başlat / Initialize joystick
}

void loop() {
  // X ve Y eksen değerlerini oku (0 - 1023 aralığında ölçeklenir)
  // Read X and Y values (scaled automatically to 0 - 1023)
  int xVal = joystick.getX();
  int yVal = joystick.getY();

  // Joystick butonuna basılıp basılmadığını kontrol et
  // Check if joystick button is pressed
  bool butonBasili = joystick.isButtonPressed();

  Serial.print("X Eksen: ");
  Serial.print(xVal);
  Serial.print(" | Y Eksen: ");
  Serial.print(yVal);
  Serial.print(" | Buton: ");
  Serial.println(butonBasili ? "BASILI / PRESSED" : "SERBEST / RELEASED");

  delay(100);
}
```

### Ne göreceksin?

Seri monitörde (115200 baud) X ve Y eksen değerleri ile butonun durumu yazar. Çubuğu hareket ettirdikçe değerler değişir.

***

## 3. Kullanılan Fonksiyonlar

| Fonksiyon | Ne yapar? |
| --- | --- |
| `begin()` | Joystick pinlerini hazırlar. |
| `getX() / getY()` | X ve Y eksenindeki konumu verir. |
| `isButtonPressed()` | Joystick'in ortasındaki tuşa basılıysa `true` döner. |

***

## 4. Sık Yapılan Hatalar

| Belirti | Olası neden | Çözüm |
| --- | --- | --- |
| Derleme hatası `E04` | Modül iki analog girişli bir kapı istiyor | `DOOR5`, `DOOR8` ya da `DOOR9` kullan |
| Modül çalışmıyor | Kablo yanlış kapıya takılı ya da koddaki kapı farklı | Kabloyu ve koddaki `DOORn` ifadesini karşılaştır |

***

## Sonraki Adım

Diğer modülleri keşfetmek için [Modüllerin Kullanımı](led.md) bölümüne, hangi modülün hangi kapıya takıldığını görmek için [Kart Şeması](../basics/board-map.md) sayfasına bak.


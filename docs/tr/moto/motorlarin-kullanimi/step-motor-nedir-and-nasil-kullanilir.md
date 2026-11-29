# Step Motor Nedir & Nasıl Kullanılır?

Step (adım) motor, tam tur yerine küçük **adımlarla** dönen motordur. Her adımda ne kadar döneceğini bildiğin için yazıcı, CNC ve hassas konumlandırma işlerinde kullanılır. Pinoo Moto, **4 adede kadar step motor** sürebilir.

***

## 1. Donanım ve Kanal Yapısı

Step motor, kartın motor çıkışlarından **bir sürücü bloğunun tamamını** (4 kanal) kullanır. Step motorlar kartın **sol ve sağ kenarındaki beyaz konnektörlere** bağlanır: solda alt alta iki, sağda alt alta iki, toplam dört step motor girişi vardır:

![Pinoo Moto kartında step motor girişleri (sol ve sağ kenardaki dört konnektör) vurgulanmış](../assets/moto-kart-step-motor-girisleri.jpg)

| Kodda kullanacağın ad | Sürücü bloğu | PCA9685 kanalları |
| --------------------- | ------------ | ----------------- |
| `STEPPER1`            | Sürücü 1     | 0 – 3             |
| `STEPPER2`            | Sürücü 2     | 4 – 7             |
| `STEPPER3`            | Sürücü 3     | 8 – 11            |
| `STEPPER4`            | Sürücü 4     | 12 – 15           |

!!! warning "Dikkat"

    Aynı bloktaki DC motor kanalları step motorla birlikte kullanılamaz. Örneğin `STEPPER1` ile `MOTOR1` ve `MOTOR2` aynı kanalları kullanır. Bu sayfadaki örnekte `STEPPER2` seçilmesinin nedeni, `MOTOR1`'in ait olduğu Sürücü 1 ile çakışmamasıdır. Ayrıntılar için [Motor Kanal Haritası](motor-kanal-haritasi.md) sayfasına bak.

!!! warning "Dikkat"

    Motorun gücü **VM1 / VM2** girişlerinden gelir. USB yeterli değildir. Kart olarak **Pinoo AVR Boards > Pinoo Moto** seçili olmalı.

***

## 2. Pinoo SDK ile Kullanım (Arduino C++)

```cpp
/**
 * @file StepperMotor.ino
 * @brief Bilingual (TR/EN) example for Pinoo Stepper motor module.
 * 
 * Bu örnek kartın motor sürücü çıkışına bağlı bir step motorun nasıl kontrol edileceğini gösterir.
 * This example demonstrates how to control a stepper motor connected to the card's motor driver output.
 */

#include <Pinoo.h>

// STEPPER2 kanalındaki Step Motor (Sürücü 2, PCA9685 kanal 4-7) / Stepper motor on channel STEPPER2 (driver block 2, PCA9685 channels 4-7)
// Kanallar: STEPPER1=0-3, STEPPER2=4-7, STEPPER3=8-11, STEPPER4=12-15 / Channels: STEPPER1=0-3, STEPPER2=4-7, STEPPER3=8-11, STEPPER4=12-15
Pinoo_Stepper stepper(STEPPER2);

void setup() {
  stepper.begin(); // Step motoru başlat / Initialize Stepper motor
}

void loop() {
  // Saat yönünde 64 adım dön (5ms gecikme ile) / Rotate 64 steps clockwise (with 5ms delay)
  stepper.stepCW(64, 5);
  delay(1000); // 1 saniye bekle / Wait 1 second

  // Saat yönünün tersine 64 adım dön (5ms gecikme ile) / Rotate 64 steps counter-clockwise (with 5ms delay)
  stepper.stepCCW(64, 5);
  delay(1000); // 1 saniye bekle / Wait 1 second

  // Motor bobinlerini serbest bırak (ısınmayı önlemek için) / Release motor coils (to prevent overheating)
  stepper.stop();
  delay(2000); // 2 saniye bekle / Wait 2 seconds
}
```

### Ne göreceksin?

Motor saat yönünde 64 adım, sonra ters yönde 64 adım döner. Sonra bobinler serbest bırakılır (motor boşa geçer) ve döngü tekrarlanır.

***

## 3. Fonksiyonlar

| Fonksiyon                         | Ne yapar?                                                                                                           |
| --------------------------------- | ------------------------------------------------------------------------------------------------------------------- |
| `Pinoo_Stepper stepper(STEPPER2)` | `STEPPER1` … `STEPPER4` bloğundaki step motoru tanımlar.                                                            |
| `begin()`                         | Sürücüyü başlatır.                                                                                                  |
| `stepCW(adım, bekleme_ms)`        | Saat yönünde verilen sayıda adım döner. Bekleme (varsayılan 5 ms) adımlar arası süredir. Küçük değer daha hızlıdır. |
| `stepCCW(adım, bekleme_ms)`       | Saat yönünün tersine döner.                                                                                         |
| `stop()`                          | Bobinlerin gücünü keser. Motor ısınmaz ama konumunu tutmaz.                                                         |

!!! info "Bilgi"

    Bir tur için gereken adım sayısı motora göre değişir. Önce `stepCW(64, 5)` ile dene, dönen miktarı gözle ve adım sayısını buna göre ayarla.

***

## 4. Sık Yapılan Hatalar

| Belirti                                           | Olası neden                                            | Çözüm                                                                         |
| ------------------------------------------------- | ------------------------------------------------------ | ----------------------------------------------------------------------------- |
| Motor titriyor ama dönmüyor                       | Bekleme çok kısa ya da bobin kabloları yanlış sırada   | Bekleme değerini artır (örn. 10 ms), kablo sırasını kontrol et                |
| Motor hiç hareket etmiyor                         | Harici güç yok ya da kart "Pinoo ONE" seçili           | VM1/VM2 gücünü kontrol et, kartı **Pinoo Moto** seç                           |
| Aynı anda DC motor da çalışıyor ve ikisi de garip | Aynı bloğu iki yerde kullandın (`STEPPER1` + `MOTOR1`) | [Motor Kanal Haritası](motor-kanal-haritasi.md)'na göre farklı bloklar kullan |
| `Pinoo_Stepper stepper;` derleme hatası           | Moto'da kanal vermek zorunlu                           | `Pinoo_Stepper stepper(STEPPER2);` yaz                                        |

***

## 5. Sonraki Adım

* [DC Motor](dc-motor-nedir-and-nasil-kullanilir.md)
* [Servo Motor](servo-nedir-and-nasil-kullanilir.md)
* [Motor Kanal Haritası](motor-kanal-haritasi.md)

# Servo Nedir & Nasıl Kullanılır?

Servo motor, verdiğin **açıya** (0 – 180 derece) gidip orada duran motordur. Robot kolu, kapı mandalı ve kamera döndürme gibi işlerde kullanılır.

![Servo motor modülü, Pinoo modül tablosunda öne çıkarılmış](../assets/moto-modul-servo-motor-modulu.jpg)

***

## 1. Donanım ve Kanal Yapısı

Pinoo Moto'da servo bir RJ11 kapısına **bağlanmaz**. Servo, kartın motor sürücüsünün (PCA9685) **tek bir kanalına** bağlanır. Kodda `Pinoo_Servo(kanal)` ile 0 – 15 arası bir kanal numarası verirsin.

Kartın üzerinde servo için ayrılmış 16 sütunluk bir pin sırası vardır. Üç satırdan oluşur: üstte **SIGNAL** (sarı), ortada **VM2** (kırmızı) ve altta **GND**. Servo kablosunun sinyal ucu SIGNAL satırına, güç ucu VM2 satırına, toprak ucu GND satırına gelir:

![Pinoo Moto kartında servo SIGNAL, VM2 ve GND pin sırası vurgulanmış](../assets/moto-kart-servo-signal-pinleri.jpg)

| Kanal aralığı | Sürücü bloğu |
| ------------- | ------------ |
| 0 – 3         | Sürücü 1     |
| 4 – 7         | Sürücü 2     |
| 8 – 11        | Sürücü 3     |
| 12 – 15       | Sürücü 4     |

!!! warning "Dikkat"

    Bir servo seçtiğin kanal, aynı numaralı DC motor ya da step motor kanalıyla çakışır. Örneğin kanal 8, `MOTOR5` ve `STEPPER3` ile aynı bloğa aittir. Bu sayfadaki örnek kanal 8'i, diğer motor örneklerinde (`MOTOR1/2`, `STEPPER2`) kullanılan kanallarla çakışmaması için seçer. Ayrıntılar için [Motor Kanal Haritası](motor-kanal-haritasi.md) sayfasına bak.

!!! danger "Önemli"

    `Pinoo_Servo(DOOR1)` gibi kapıyla servo tanımlarsan Moto'da derleme hatası (**E14**) alırsın. Moto'da servo için kanal numarası kullan.

!!! info "Bilgi"

    **Servo ve DC motor aynı programda:** Motor sürücüsünün tek bir PWM frekansı vardır. `begin()` çağrısı bunu servo için 50 Hz'e ayarlar. Pinoo Moto'da yaptığımız testte servo çağrıldıktan sonra DC motorlar aynı hızda dönmeye devam etti, yani birlikte kullanabilirsin. Yine de servo ve DC motoru aynı sürücü bloğunda kullanma.

***

## 2. Pinoo SDK ile Kullanım (Arduino C++)

```cpp
/**
 * @file Servo.ino
 * @brief Bilingual (TR/EN) example for Pinoo Servo motor module.
 * 
 * Bu örnek Pinoo Moto'nun motor sürücüsünün (PCA9685) 8. kanalına bağlı servo motorun nasıl kontrol edileceğini gösterir.
 * Pinoo Moto'da servo bir kapıya (DOOR) değil, motor sürücü kanalına (0-15) bağlanır.
 * This example demonstrates how to control a servo motor connected to channel 8 of the Pinoo Moto motor driver (PCA9685).
 * On Pinoo Moto a servo connects to a motor driver channel (0-15), not to a door.
 */

#include <Pinoo.h>

// PCA9685 kanal 8'e (Sürücü 3) bağlı Servo motor / Servo motor connected to PCA9685 channel 8 (driver block 3)
Pinoo_Servo myServo(8);

void setup() {
  myServo.begin(); // Servo motoru başlat / Initialize servo
}

void loop() {
  // 0 dereceye git / Move to 0 degrees
  myServo.write(0);
  delay(1000);

  // 90 dereceye git / Move to 90 degrees
  myServo.write(90);
  delay(1000);

  // 180 dereceye git / Move to 180 degrees
  myServo.write(180);
  delay(1000);
}
```

### Ne göreceksin?

Servo kolu 1 saniye arayla 0°, 90° ve 180° konumlarına gider ve döngü tekrarlanır.

***

## 3. Fonksiyonlar

| Fonksiyon                  | Ne yapar?                                            |
| -------------------------- | ---------------------------------------------------- |
| `Pinoo_Servo servo(kanal)` | 0 – 15 arası sürücü kanalındaki servoyu tanımlar.    |
| `begin()`                  | Servoyu başlatır (sürücünün frekansını 50 Hz yapar). |
| `write(açı)`               | Servoyu 0 – 180 derece arasındaki açıya götürür.     |
| `read()`                   | Son verilen açıyı döndürür.                          |
| `detach()`                 | Servo sinyalini keser, servo serbest kalır.          |

***

## 4. Sık Yapılan Hatalar

| Belirti                                            | Olası neden                           | Çözüm                                                  |
| -------------------------------------------------- | ------------------------------------- | ------------------------------------------------------ |
| Servo titriyor / yetersiz güç                      | Servo USB'den besleniyor              | Harici gücü (VM1/VM2) bağla                            |
| Servo hiç dönmüyor                                 | Kablo ters ya da yanlış kanala takılı | Kanal numarasını ve kablo yönünü kontrol et            |
| Derleme hatası E14                                 | `Pinoo_Servo(DOOR1)` yazılmış         | `Pinoo_Servo(8)` gibi kanal numarası kullan            |
| Aynı kanalı hem servo hem DC/step olarak kullandım | Kanal çakışması                       | [Motor Kanal Haritası](motor-kanal-haritasi.md)'na bak |

***

## 5. Sonraki Adım

* [DC Motor](dc-motor-nedir-and-nasil-kullanilir.md)
* [Step Motor](step-motor-nedir-and-nasil-kullanilir.md)
* [Motor Kanal Haritası](motor-kanal-haritasi.md)

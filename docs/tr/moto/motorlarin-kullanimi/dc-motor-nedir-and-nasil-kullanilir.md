# DC Motor Nedir & Nasıl Kullanılır?

DC motor, bataryadan gelen elektrikle dönen en yaygın motordur. Robot arabanın tekerleklerini döndüren motorlar genellikle DC motordur. Pinoo Moto, **8 adede kadar DC motoru** bağımsız olarak sürebilir. Yönünü ve hızını kodla belirlersin.

***

## 1. Donanım ve Kanal Yapısı

DC motorlar kartın **motor çıkışlarına** dışarıdan bağlanır (RJ11 kapılarına değil). Kartın üst kenarındaki beyaz konnektörler motor çıkışlarıdır. Hangi motoru hangi çıkışa bağladıysan kodda o kanalı seçersin:

![Pinoo Moto kartında motor çıkışları vurgulanmış](../assets/moto-kart-dc-motor-cikislari.jpg)

| Kodda kullanacağın ad | Sürücü bloğu |
| --------------------- | ------------ |
| `MOTOR1`, `MOTOR2`    | Sürücü 1     |
| `MOTOR3`, `MOTOR4`    | Sürücü 2     |
| `MOTOR5`, `MOTOR6`    | Sürücü 3     |
| `MOTOR7`, `MOTOR8`    | Sürücü 4     |

Pinoo Moto'da "sol" ya da "sağ" motor ayrımı yoktur. 8 çıkışın hepsi birbirinden bağımsızdır, istediğin motoru istediğin çıkışa bağlayıp kodda o çıkışın adını (`MOTOR1` … `MOTOR8`) yazarsın.

!!! info "Bilgi"

    Her sürücü bloğu iki DC motor sürebilir. Aynı bloğu step motor ya da servo için de kullanıyorsan çakışma olur. Ayrıntılar için [Motor Kanal Haritası](motor-kanal-haritasi.md) sayfasına bak.

!!! warning "Dikkat"

    Motorların gücü **VM1 / VM2** girişlerinden gelir. USB yalnızca kartı çalıştırır, motorları döndürmeye yetmez. Motor dönmüyorsa önce harici gücü kontrol et.

!!! danger "Önemli"

    Arduino IDE'de kart olarak **Pinoo AVR Boards > Pinoo Moto** seçili olmalı. "Arduino Uno" seçersen kod derlenmez ve `Pinoo.h: No such file or directory` hatası alırsın, çünkü Pinoo kütüphanesi yalnızca Pinoo kartları seçiliyken görünür. Bu durumda kartı **Pinoo Moto** olarak değiştir. Bkz. [Sorun Giderme](../../moto/sorun-giderme.md).

***

## 2. Pinoo SDK ile Kullanım (Arduino C++)

Aşağıdaki örnek `MOTOR1` ve `MOTOR2` çıkışlarına bağlı iki motoru ileri, dur, geri ve fren sırasıyla çalıştırır.

```cpp
/**
 * @file DcMotor.ino
 * @brief Bilingual (TR/EN) example for Pinoo Moto DC motor outputs.
 * 
 * Pinoo Moto üzerinde 8 adet DC motor çıkışı vardır: MOTOR1 ... MOTOR8.
 * "Sol" / "sağ" ayrımı yoktur; her çıkış bağımsızdır ve istediğin motoru istediğin
 * çıkışa bağlayabilirsin. Bu örnek MOTOR1 ve MOTOR2'ye bağlı iki motoru sürer.
 * Sürücü blokları: MOTOR1+MOTOR2, MOTOR3+MOTOR4, MOTOR5+MOTOR6, MOTOR7+MOTOR8.
 * 
 * Pinoo Moto has 8 DC motor outputs: MOTOR1 ... MOTOR8.
 * There is no "left" / "right": every output is independent and you can connect
 * any motor to any output. This example drives two motors on MOTOR1 and MOTOR2.
 * Driver blocks: MOTOR1+MOTOR2, MOTOR3+MOTOR4, MOTOR5+MOTOR6, MOTOR7+MOTOR8.
 */

#include <Pinoo.h>

// Motorları tanımla / Declare the motors (MOTOR1 ... MOTOR8)
Pinoo_DcMotor motor1(MOTOR1);
Pinoo_DcMotor motor2(MOTOR2);

void setup() {
  motor1.begin();  // Motorları başlat / Initialize motors
  motor2.begin();
}

void loop() {
  // Motorları ileri tam hız sür / Drive motors forward full speed
  motor1.setSpeed(255);
  motor2.setSpeed(255);
  delay(2000);

  // Motorları durdur / Stop motors
  motor1.stop();
  motor2.stop();
  delay(1000);

  // Motorları geri tam hız sür / Drive motors backward full speed
  motor1.setSpeed(-255);
  motor2.setSpeed(-255);
  delay(2000);

  // Motorları kilitle (aktif fren) / Actively brake motors
  motor1.brake();
  motor2.brake();
  delay(2000);
}
```

### Ne göreceksin?

Motorlar 2 saniye ileri döner, 1 saniye durur, 2 saniye geri döner, sonra 2 saniye frenlenir ve döngü başa döner. Bir motor ters yöne dönüyorsa motorun iki kablosunu çıkışta yer değiştir ya da hızın işaretini ters çevir.

***

## 3. Fonksiyonlar

| Fonksiyon                     | Ne yapar?                                                              |
| ----------------------------- | ---------------------------------------------------------------------- |
| `Pinoo_DcMotor motor(MOTOR1)` | `MOTOR1` … `MOTOR8` kanalındaki motoru tanımlar.                       |
| `begin()`                     | Motor sürücüsünü başlatır. `setup()` içinde bir kez çağır.             |
| `setSpeed(hız)`               | Hız ve yön: `-255` (geri tam hız) … `0` (dur) … `255` (ileri tam hız). |
| `stop()`                      | Motoru serbest bırakır, kendi hızıyla yavaşlayarak durur.              |
| `brake()`                     | Motoru kilitler, hızlıca durdurur (aktif fren).                        |

***

## 4. Sık Yapılan Hatalar

| Belirti                                               | Olası neden                                            | Çözüm                                                                                        |
| ----------------------------------------------------- | ------------------------------------------------------ | -------------------------------------------------------------------------------------------- |
| Motor hiç dönmüyor                                    | Harici güç (VM1/VM2) yok ya da kart "Pinoo ONE" seçili | Gücü kontrol et, kartı **Pinoo Moto** seç                                                    |
| Motor ters dönüyor                                    | Kablolar ters bağlı                                    | Kabloları değiştir ya da `setSpeed(-hız)` kullan                                             |
| Motor çok yavaş / titriyor                            | Düşük hız değeri (örn. 30) motoru döndürmeye yetmiyor  | Hızı artır (100 ve üzeri dene)                                                               |
| Servo ile aynı bloğu paylaşınca motor garip çalışıyor | Aynı sürücü bloğunda iki motor türü kullanılıyor       | Servo ve DC motoru farklı bloklara tak, bkz. [Motor Kanal Haritası](motor-kanal-haritasi.md) |

***

## 5. Sonraki Adım

* [Step Motor](step-motor-nedir-and-nasil-kullanilir.md)
* [Servo Motor](servo-nedir-and-nasil-kullanilir.md)
* [Motor Kanal Haritası](motor-kanal-haritasi.md)

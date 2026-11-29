# Motor Kanal Haritası

Pinoo Moto'da DC motor, step motor ve servo motorların hepsi aynı **16 kanallı motor sürücüsünden** (PCA9685) gelir. Hangi motoru hangi kanala bağladığını ve hangilerinin aynı anda kullanılamayacağını bu sayfada öğrenirsin.

***

## 1. Motor Sistemi Nasıl Çalışır?

![Pinoo Moto motor kanal haritası](../assets/moto-motor-kanal-haritasi.svg)

Kart üzerindeki ana işlemci (ATmega328P) motor sürücüsüyle I2C hattı (A4 / A5) üzerinden konuşur. Sürücü 16 PWM kanalı üretir ve bu kanallar 4 adet TB6612 motor sürücü entegresine gider. Her entegre **4 kanallık bir blok** oluşturur:

* Bir blok **iki DC motor** sürebilir,
* ya da **bir step motor** sürebilir,
* ya da **servo** kanalı olarak kullanılabilir.

Motorlar VM1 / VM2 güç hatlarından beslenir.

***

## 2. Kanal Tablosu

| Sürücü bloğu | PCA kanalları | DC motorlar                           | Step motor | Servo kanalları |
| ------------ | ------------- | ------------------------------------- | ---------- | --------------- |
| **Sürücü 1** | 0 – 3         | `MOTOR1` (0, 1) + `MOTOR2` (2, 3)     | `STEPPER1` | 0 – 3           |
| **Sürücü 2** | 4 – 7         | `MOTOR3` (4, 5) + `MOTOR4` (6, 7)     | `STEPPER2` | 4 – 7           |
| **Sürücü 3** | 8 – 11        | `MOTOR5` (8, 9) + `MOTOR6` (10, 11)   | `STEPPER3` | 8 – 11          |
| **Sürücü 4** | 12 – 15       | `MOTOR7` (12, 13) + `MOTOR8` (14, 15) | `STEPPER4` | 12 – 15         |

Moto'da sol ya da sağ motor ayrımı yoktur: 8 motor çıkışı birbirinden bağımsızdır ve kodda `MOTOR1` … `MOTOR8` adlarıyla seçilir.

!!! danger "Önemli"

    **Önemli kural:** Aynı kanalı iki farklı motor nesnesiyle kullanma. En güvenli yol, bir sürücü bloğunu aynı anda yalnızca tek türde kullanmaktır. Pinoo Moto'da yapılan testte `MOTOR1` ile `STEPPER1` birlikte çalıştırıldığında ikisi de düzgün çalışmadı.

    * `STEPPER1`, kanal 0–3'ün tamamını kullanır. Bu yüzden `MOTOR1` (kanal 0, 1) ve `MOTOR2` (kanal 2, 3) ile birlikte çalıştırılamaz.
    * `Pinoo_Servo(2)` kanal 2'yi kullanır. Bu kanal `MOTOR2`'nin kanallarından biridir, yani `MOTOR2` ile birlikte kullanılamaz.
    * `MOTOR1` ile `STEPPER2` farklı kanalları kullanır, birlikte çalışabilir.

***

## 3. Çakışmasız Örnek

Aşağıdaki örnekte her motor farklı bir sürücü bloğunda olduğu için çakışma olmaz:

| Motor      | Nesne            | Sürücü bloğu |
| ---------- | ---------------- | ------------ |
| DC motor   | `MOTOR1`         | Sürücü 1     |
| Step motor | `STEPPER2`       | Sürücü 2     |
| Servo      | `Pinoo_Servo(8)` | Sürücü 3     |

```cpp
#include <Pinoo.h>

// DC motor MOTOR1 kanalında (Sürücü 1)
Pinoo_DcMotor dcMotor(MOTOR1);

// Step motor STEPPER2 kanalında (Sürücü 2)
Pinoo_Stepper stepper(STEPPER2);

// Servo 8. kanalda (Sürücü 3)
Pinoo_Servo servo(8);

void setup() {
  dcMotor.begin();
  stepper.begin();
  servo.begin();
}

void loop() {
  // 1. DC motor testi
  dcMotor.setSpeed(255);   // Tam hız ileri
  delay(1500);
  dcMotor.setSpeed(-255);  // Tam hız geri
  delay(1500);
  dcMotor.stop();          // Motoru durdur
  delay(1000);

  // 2. Step motor testi
  stepper.stepCW(100, 5);  // 100 adım saat yönünde
  delay(1000);
  stepper.stepCCW(100, 5); // 100 adım saat yönünün tersine
  delay(1000);
  stepper.stop();          // Sargıları serbest bırak
  delay(1000);

  // 3. Servo testi
  servo.write(0);
  delay(1000);
  servo.write(90);
  delay(1000);
  servo.write(180);
  delay(1000);
  servo.detach();          // Servoyu serbest bırak
  delay(2000);
}
```

Bu kod, Arduino IDE'de **Dosya > Örnekler > Pinoo Modules > Pinoo\_Moto > Motors\_Control** yolundan da açılabilir.

***

## 4. DC Motor Nasıl Sürülür?

Her DC motor iki kanal kullanır: bir kanal **yönü**, diğeri **hızı** belirler.

* `setSpeed(255)`: Tam hız ileri.
* `setSpeed(-255)`: Tam hız geri.
* `setSpeed(0)` ya da `stop()`: Motor serbest kalır.
* `brake()`: Motoru kilitler, hızlı durdurmak için kullanılır.

Hız değeri **-255 ile 255** arasındadır.

***

## 5. Sık Yapılan Hatalar

| Belirti                           | Olası neden                                             | Çözüm                                                              |
| --------------------------------- | ------------------------------------------------------- | ------------------------------------------------------------------ |
| Motor hiç dönmüyor                | Motor gücü (VM) bağlı değil                             | VM girişine uygun güç kaynağını bağla                              |
| İki motor da tuhaf davranıyor     | Aynı bloktaki kanallar iki farklı nesneyle kullanılıyor | Tabloya bakıp her motoru ayrı bir sürücü bloğuna ata               |
| Motor ters dönüyor                | Motorun kabloları ters takılı                           | Kabloları ters çevir ya da `setSpeed` değerinin işaretini değiştir |
| Motor beklenen kanalda çalışmıyor | Arduino IDE'de yanlış kart seçili                       | **Pinoo AVR Boards > Pinoo Moto** seç                              |

Daha fazla çözüm için [Sorun Giderme](../../moto/sorun-giderme.md) sayfasına bak.

***

## Sonraki Adım

* [DC Motor Nedir & Nasıl Kullanılır?](dc-motor-nedir-and-nasil-kullanilir.md)
* [Step Motor Nedir & Nasıl Kullanılır?](step-motor-nedir-and-nasil-kullanilir.md)
* [Servo Nedir & Nasıl Kullanılır?](servo-nedir-and-nasil-kullanilir.md)

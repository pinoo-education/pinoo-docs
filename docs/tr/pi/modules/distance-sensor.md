---
icon: material/ruler
---

# Ultrasonik Mesafe Sensörü Nedir? Nasıl Kullanılır?

![Ultrasonik Mesafe Sensörü, Pinoo modül tablosunda öne çıkarılmış](../assets/modul-ultrasonik-mesafe-sensoru.jpg){ width="420" loading=lazy }

### Ultrasonik mesafe sensörü nedir?

Bu sensör bir nesnenin ne kadar uzakta olduğunu ölçer. Bunu ses dalgalarıyla yapar.

### Ne işe yarar?

* Engel algılar
* Mesafe ölçer
* Robot projelerinde yön bulmaya yardım eder

### Karıştırılabilecek terimler

* **Ultrasonik** — İnsan kulağının duyamadığı yüksek frekanslı sestir.
* **Trigger** — Sensörün sesi gönderdiği uçtur.
* **Echo** — Geri dönen sesi okuyan uçtur.

### Nereye takılır?

Ultrasonik mesafe sensörü, Pinoo Pi üzerindeki **3 ve 8 numaralı mor-yeşil kapılara** takılır. Bu sayfadaki kod sensörün **Kapı 3**'e takıldığını varsayar: trig Kapı 3'ün ikinci pini olan **pin 3**, echo `PORT_3A` (pin 2). Ölçülen mesafe **Kapı 8**'e takılan LCD ekranda görünür.

![Pinoo Pi Kartı](../assets/pinoo-pi-kart-resmi-2.png){ width="375" loading=lazy }
/// caption
Pinoo Pi Kartı
///
### Arduino IDE kodu

```cpp
//Pinoo Studio

#include <Wire.h>
#include <LiquidCrystal_I2C.h>

LiquidCrystal_I2C lcd_I2C(0x27, 16, 2);
 float getDistance(int trig, int echo)
 {
     digitalWrite(trig, LOW);
     delayMicroseconds(2);
     digitalWrite(trig, HIGH);
     delayMicroseconds(10);
     digitalWrite(trig, LOW);
     return pulseIn(echo, HIGH, 30000) / 58.0;
  }

float mesafe;

void setup() {
	Wire.setSDA(PORT_8B);  // LCD Kapı 8'de: I2C hattını Kapı 8'e yönlendir
	Wire.setSCL(PORT_8A);
	lcd_I2C.init();
	lcd_I2C.backlight();
	pinMode(3, OUTPUT);        // trig: Kapı 3'ün 2. pini (pin 3)
	pinMode(PORT_3A, INPUT);   // echo: Kapı 3 (PORT_3A = pin 2)


	lcd_I2C.clear();
}

void loop() {


	mesafe = getDistance(3, PORT_3A);
	lcd_I2C.setCursor(0, 0);
	lcd_I2C.print((String("Mesafe: ") + String(mesafe)));
	delay(0.3 * 1000);

	_loop();
	 delay(20);
}

void _delay(float seconds){
   long endTime = millis() + seconds * 1000;
   while(millis() < endTime)_loop();
}
void _loop(){
}
```


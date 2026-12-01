---
icon: material/thermometer
---

# Sıcaklık-Nem Sensörü Nedir? Nasıl Kullanılır?

![Sıcaklık-Nem Sensörü, Pinoo modül tablosunda öne çıkarılmış](../assets/modul-sicaklik-nem-sensoru.jpg){ width="420" loading=lazy }

### Sıcaklık-nem sensörü nedir?

Bu sensör havanın sıcaklığını ve nemini ölçer. Tek modülle iki farklı bilgi alırsın.

### Ne işe yarar?

* Hava durumunu izler
* Ortam koşullarını ölçer
* Akıllı sera ve sınıf projelerinde kullanılır

### Karıştırılabilecek terimler

* **Sıcaklık** — Ortamın ne kadar sıcak ya da soğuk olduğudur.
* **Nem** — Havada bulunan su buharı oranıdır.
* **Yüzde** — Nem değerinin oran olarak gösterilmesidir.

### Nereye takılır?

Sıcaklık-nem sensörü, Pinoo Pi üzerindeki **3-8 arasındaki mor kapılara** takılır. Bu sayfadaki kod sensörün **Kapı 3**'e takıldığını varsayar; başka bir kapı kullanırsan koddaki `PORT_3`'ü değiştir. Örnekteki LCD ekran **Kapı 8**'e takılır.

![Pinoo Pi Kartı](../assets/pinoo-pi-kart-resmi-2.png){ width="375" loading=lazy }
/// caption
Pinoo Pi Kartı
///
### Arduino IDE kodu

```cpp
//Pinoo Studio

#include <Wire.h>
#include <LiquidCrystal_I2C.h> 
#include "DHT.h"

LiquidCrystal_I2C lcd_I2C(0x27, 16, 2); 
DHT dht_1(PORT_3, 11);

float sicaklik;
float nem;

void setup() {
	Wire.setSDA(PORT_8B);  // LCD Kapı 8'de: I2C hattını Kapı 8'e yönlendir
	Wire.setSCL(PORT_8A);
	lcd_I2C.init(); 
	lcd_I2C.backlight(); 
	dht_1.begin();
	
	
	lcd_I2C.clear(); 
}

void loop() {
	
	
	sicaklik = dht_1.readTemperature();
	nem = dht_1.readHumidity();
	lcd_I2C.setCursor(0, 0); 
	lcd_I2C.print((String("Sicaklik: ") + String(sicaklik))); 
	lcd_I2C.setCursor(0, 1); 
	lcd_I2C.print((String("Nem: ") + String(nem))); 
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


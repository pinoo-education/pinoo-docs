---
icon: material/knob
---

# Potansiyometre Nedir? Nasıl Kullanılır?

![Potansiyometre, Pinoo modül tablosunda öne çıkarılmış](../assets/modul-potansiyometre.jpg){ width="420" loading=lazy }

### Potansiyometre nedir?

Potansiyometre, çevrildikçe değeri değişen ayar düğmesidir.

Bir şeyi az, orta ya da çok yapmak istediğinde kullanışlıdır.

### Ne işe yarar?

* Parlaklık ayarlar
* Ses seviyesini etkiler
* Motor hızını kontrol etmeye yardım eder

### Karıştırılabilecek terimler

* **Direnç** — Elektriğin geçişini etkileyen özelliktir.
* **Analog değer** — Sürekli değişebilen değerdir.

### Nereye takılır?

Potansiyometre, Pinoo Pi üzerindeki **1 ve 2 numaralı kırmızı kapılara** takılır. Bu sayfadaki kod potansiyometrenin **Kapı 2**'ye takıldığını varsayar; Kapı 1'e takarsan koddaki `PORT_2A` yerine `PORT_1A` yaz. Örnekteki LCD ekran **Kapı 8**'e takılır.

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

float potansiyometre;

void setup() {
	Wire.setSDA(PORT_8B);  // LCD Kapı 8'de: I2C hattını Kapı 8'e yönlendir
	Wire.setSCL(PORT_8A);
	lcd_I2C.init(); 
	lcd_I2C.backlight(); 
	pinMode(PORT_2A, INPUT);
	
	
	lcd_I2C.clear(); 
}

void loop() {
	
	
	potansiyometre = analogRead(PORT_2A);
	lcd_I2C.setCursor(0, 0); 
	lcd_I2C.print((String("Potansiyometre: ") + String(potansiyometre))); 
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


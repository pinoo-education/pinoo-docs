---
icon: material/water
---

# Su Seviye Sensörü Nedir? Nasıl Kullanılır?

### Su seviye sensörü nedir?

Su seviye sensörü, bir yerdeki su miktarını ya da yüksekliğini algılar.

Kapta su var mı, az mı, çok mu gibi bilgileri anlamana yardım eder.

### Ne işe yarar?

* Su varlığını kontrol eder
* Taşma uyarısı kurar
* Su deposu projelerinde kullanılır

### Karıştırılabilecek terimler

* **Seviye** — Suyun yüksekliğidir.
* **Analog değer** — Değer kademeli olarak değişir.

### Nereye takılır?

Su seviye sensörü, Pinoo Pi üzerindeki **1 ve 2 numaralı kırmızı kapılara** takılır.
![Pinoo Pi Kartı](../assets/pinoo-pi-kart-resmi-2.png){ width="375" loading=lazy }
/// caption
Pinoo Pi Kartı
///
### Pinoo Studio ile kullanım

Videodaki örnekte su seviyesini okuyup ekranda gösterebilirsin.

[https://drive.google.com/file/d/1cR6GWIzdzNVXv9pFzCtdyoxpnuWYjf7O/view?usp=drive_link](https://drive.google.com/file/d/1cR6GWIzdzNVXv9pFzCtdyoxpnuWYjf7O/view?usp=drive_link)

### Arduino IDE kodu

```cpp
//Pinoo Studio

#include <LiquidCrystal_I2C.h> 

LiquidCrystal_I2C lcd_I2C(0x27, 16, 2); 

float suseviye;

void setup() {
	lcd_I2C.init(); 
	lcd_I2C.backlight(); 
	pinMode(26, INPUT);
	
	
	lcd_I2C.clear(); 
}

void loop() {
	
	
	suseviye = analogRead(26);
	lcd_I2C.setCursor(0, 0); 
	lcd_I2C.print((String("Su Seviye: ") + String(suseviye))); 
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

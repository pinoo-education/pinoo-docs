---
icon: material/knob
---

# Potansiyometre Nedir? Nasıl Kullanılır?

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

Potansiyometre, Pinoo Pi üzerindeki **1 ve 2 numaralı kırmızı kapılara** takılır.
![Pinoo Pi Kartı](../assets/pinoo-pi-kart-resmi-2.png){ width="375" loading=lazy }
/// caption
Pinoo Pi Kartı
///
### Pinoo Studio ile kullanım

Videodaki örnekte çevirdiğin değeri ekranda göstermeyi deneyebilirsin.

[https://drive.google.com/file/d/1eP0o23TzKzO_I5s-JHA-g-lga3y1mgS8/view?usp=drive_link](https://drive.google.com/file/d/1eP0o23TzKzO_I5s-JHA-g-lga3y1mgS8/view?usp=drive_link)

### Arduino IDE kodu

```cpp
//Pinoo Studio

#include <LiquidCrystal_I2C.h> 

LiquidCrystal_I2C lcd_I2C(0x27, 16, 2); 

float potansiyometre;

void setup() {
	lcd_I2C.init(); 
	lcd_I2C.backlight(); 
	pinMode(26, INPUT);
	
	
	lcd_I2C.clear(); 
}

void loop() {
	
	
	potansiyometre = analogRead(26);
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

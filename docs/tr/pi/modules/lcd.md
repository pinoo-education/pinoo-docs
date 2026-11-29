---
icon: material/monitor
---

# LCD Ekran Nedir? Nasıl Kullanılır?

### LCD ekran nedir?

LCD ekran, yazı ve basit bilgileri göstermek için kullanılan ekrandır.

Projede ölçtüğün değeri görmek istiyorsan çok kullanışlıdır.

### Ne işe yarar?

* Sensör verisi gösterir
* Mesaj yazar
* Sistem durumunu ekranda sunar

### Karıştırılabilecek terimler

* **LCD** — Sıvı kristal ekran teknolojisidir.
* **Ekran satırı** — Yazının göründüğü yatay alandır.
* **I2C** — Bazı ekranların kartla haberleşme yöntemidir.

### Nereye takılır?

LCD ekran, Pinoo Pi üzerindeki **8 numaralı mor-yeşil kapıya** takılır.
![Pinoo Pi Kartı](../assets/pinoo-pi-kart-resmi-2.png){ width="375" loading=lazy }
/// caption
Pinoo Pi Kartı
///
### Pinoo Studio ile kullanım

Videodaki örnekte ekrana yazı yazdırmayı deneyebilirsin.

[https://drive.google.com/file/d/1B0FUls08UHs0fnBYOfycS6hivfwGImeM/view?usp=drive_link](https://drive.google.com/file/d/1B0FUls08UHs0fnBYOfycS6hivfwGImeM/view?usp=drive_link)

### Arduino IDE kodu

```cpp
//Pinoo Studio

#include <LiquidCrystal_I2C.h> 

LiquidCrystal_I2C lcd_I2C(0x27, 16, 2); 

void setup() {
	lcd_I2C.init(); 
	lcd_I2C.backlight(); 
	
	
	lcd_I2C.clear(); 
	lcd_I2C.setCursor(0, 0); 
	lcd_I2C.print("merhaba"); 
}

void loop() {
	
	
	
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

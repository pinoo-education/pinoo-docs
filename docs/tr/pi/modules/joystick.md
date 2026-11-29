---
icon: material/gamepad-variant
---

# Joystick Nedir? Nasıl Kullanılır?

### Joystick nedir?

Joystick, yön kontrolü yapmanı sağlayan bir giriş modülüdür. Sağa, sola, yukarı ve aşağı hareket ettirebilirsin.

Çoğu joystick'in ortasında bir basma tuşu da bulunur.

### Ne işe yarar?

* Yön kontrolü sağlar
* Oyun benzeri projelerde kullanılır
* Hareketli robotları yönetmeye yardım eder

### Karıştırılabilecek terimler

* **X ekseni** — Sağ ve sol hareketidir.
* **Y ekseni** — Yukarı ve aşağı hareketidir.
* **Analog değer** — Hareket miktarına göre değişen sayıdır.

### Nereye takılır?

Joystick, Pinoo Pi üzerindeki **1 ve 2 numaralı kırmızı-sarı kapılara** takılır.
![Pinoo Pi Kartı](../assets/pinoo-pi-kart-resmi-2.png){ width="375" loading=lazy }
/// caption
Pinoo Pi Kartı
///
### Pinoo Studio ile kullanım

Joystick ile X ve Y eksen değerlerini okuyarak yön kontrolü yapabilirsin.

!!! info "Bilgi"

    Bu sayfa için uygulama videosu ayrıca eklenecek.

### Arduino IDE kodu

```cpp
//Pinoo Studio

#include <LiquidCrystal_I2C.h> 

LiquidCrystal_I2C lcd_I2C(0x27, 16, 2); 

float x;
float y;

void setup() {
	lcd_I2C.init(); 
	lcd_I2C.backlight(); 
	pinMode(0 + 0, INPUT); 
	analogReadResolution(10); 
	pinMode(0 + 1, INPUT); 
	
	
	lcd_I2C.clear(); 
}

void loop() {
	
	
	x = analogRead(0 + 0);
	y = analogRead(0 + 1);
	lcd_I2C.setCursor(0, 0); 
	lcd_I2C.print((String("x:") + String(x))); 
	lcd_I2C.setCursor(0, 1); 
	lcd_I2C.print((String("y:") + String(y))); 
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

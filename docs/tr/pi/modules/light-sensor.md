---
icon: material/brightness-6
---

# Işık Şiddeti Sensörü Nedir? Nasıl Kullanılır?

### Işık şiddeti sensörü nedir?

Bu sensör ortamın ne kadar aydınlık ya da karanlık olduğunu ölçer. LDR adıyla da bilinir.

### Ne işe yarar?

* Gece lambası yapar
* Işığa göre tepki veren projeler kurar
* Ortam parlaklığını ölçer

### Karıştırılabilecek terimler

* **LDR** — Işığa duyarlı dirençtir.
* **Analog değer** — Işık arttıkça ya da azaldıkça değişen değerdir.

### Nereye takılır?

Işık şiddeti sensörü, Pinoo Pi üzerindeki **1 ve 2 numaralı kırmızı kapılara** takılır.
![Pinoo Pi Kartı](../assets/pinoo-pi-kart-resmi-2.png){ width="375" loading=lazy }
/// caption
Pinoo Pi Kartı
///
### Pinoo Studio ile kullanım

Videodaki örnekte ışık değerini okuyup ekranda göstermeyi deneyebilirsin.

[https://drive.google.com/file/d/1lnvCVYhUALOIBmnmnu-IPDkjRQOv4ck2/view?usp=drive_link](https://drive.google.com/file/d/1lnvCVYhUALOIBmnmnu-IPDkjRQOv4ck2/view?usp=drive_link)

### Arduino IDE kodu

```cpp
//Pinoo Studio

#include <LiquidCrystal_I2C.h> 

LiquidCrystal_I2C lcd_I2C(0x27, 16, 2); 

float ldr;

void setup() {
	lcd_I2C.init(); 
	lcd_I2C.backlight(); 
	pinMode(26, INPUT);
	
	
	lcd_I2C.clear(); 
}

void loop() {
	
	
	ldr = analogRead(26);
	lcd_I2C.setCursor(0, 0); 
	lcd_I2C.print((String("LDR: ") + String(ldr))); 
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

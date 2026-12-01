---
icon: material/brightness-6
---

# Işık Şiddeti Sensörü Nedir? Nasıl Kullanılır?

![Işık Şiddeti Sensörü, Pinoo modül tablosunda öne çıkarılmış](../assets/modul-isik-siddeti-sensoru.jpg){ width="420" loading=lazy }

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

Işık şiddeti sensörü, Pinoo Pi üzerindeki **1 ve 2 numaralı kırmızı kapılara** takılır. Bu sayfadaki kod sensörün **Kapı 2**'ye takıldığını varsayar; Kapı 1'e takarsan koddaki `PORT_2A` yerine `PORT_1A` yaz. Örnekteki LCD ekran **Kapı 8**'e takılır.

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

float ldr;

void setup() {
	Wire.setSDA(PORT_8B);  // LCD Kapı 8'de: I2C hattını Kapı 8'e yönlendir
	Wire.setSCL(PORT_8A);
	lcd_I2C.init(); 
	lcd_I2C.backlight(); 
	pinMode(PORT_2A, INPUT);
	
	
	lcd_I2C.clear(); 
}

void loop() {
	
	
	ldr = analogRead(PORT_2A);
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


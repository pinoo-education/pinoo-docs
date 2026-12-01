---
icon: material/water
---

# Su Seviye Sensörü Nedir? Nasıl Kullanılır?

![Su Seviye Sensörü, Pinoo modül tablosunda öne çıkarılmış](../assets/modul-su-seviye-sensoru.jpg){ width="420" loading=lazy }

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

Su seviye sensörü, Pinoo Pi üzerindeki **1 ve 2 numaralı kırmızı kapılara** takılır. Bu sayfadaki kod sensörün **Kapı 2**'ye takıldığını varsayar; Kapı 1'e takarsan koddaki `PORT_2A` yerine `PORT_1A` yaz. Örnekteki LCD ekran **Kapı 8**'e takılır.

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

float suseviye;

void setup() {
	Wire.setSDA(PORT_8B);  // LCD Kapı 8'de: I2C hattını Kapı 8'e yönlendir
	Wire.setSCL(PORT_8A);
	lcd_I2C.init(); 
	lcd_I2C.backlight(); 
	pinMode(PORT_2A, INPUT);
	
	
	lcd_I2C.clear(); 
}

void loop() {
	
	
	suseviye = analogRead(PORT_2A);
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


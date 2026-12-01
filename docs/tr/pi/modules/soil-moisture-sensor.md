---
icon: material/sprout
---

# Toprak Nem Sensörü Nedir? Nasıl Kullanılır?

![Toprak Nem Sensörü, Pinoo modül tablosunda öne çıkarılmış](../assets/modul-toprak-nem-sensoru.jpg){ width="420" loading=lazy }

### Toprak nem sensörü nedir?

Toprak nem sensörü, toprağın ıslak mı kuru mu olduğunu ölçer. Bitki ve sera projelerinde çok işe yarar.

### Ne işe yarar?

* Sulama zamanı belirler
* Toprağın durumunu izler
* Akıllı bitki projeleri kurar

### Karıştırılabilecek terimler

* **Nem** — Su miktarıdır.
* **Analog değer** — Değer yavaş yavaş değişir. Sadece açık-kapalı değildir.

### Nereye takılır?

Toprak nem sensörü, Pinoo Pi üzerindeki **1 ve 2 numaralı kırmızı kapılara** takılır. Bu sayfadaki kod sensörün **Kapı 2**'ye takıldığını varsayar; Kapı 1'e takarsan koddaki `PORT_2A` yerine `PORT_1A` yaz. Örnekteki LCD ekran **Kapı 8**'e takılır.

![Pinoo Pi Kartı](../assets/pinoo-pi-kart-resmi-2.png){ width="375" loading=lazy }
/// caption
Pinoo Pi Kartı
///
!!! info "Bilgi"

    Kırmızı kapılar analog modüller içindir. Bu sensör de ölçüm değeri ürettiği için analog çalışır.

### Arduino IDE kodu

```cpp
//Pinoo Studio

#include <Wire.h>
#include <LiquidCrystal_I2C.h> 

LiquidCrystal_I2C lcd_I2C(0x27, 16, 2); 

float nem;

void setup() {
	Wire.setSDA(PORT_8B);  // LCD Kapı 8'de: I2C hattını Kapı 8'e yönlendir
	Wire.setSCL(PORT_8A);
	lcd_I2C.init(); 
	lcd_I2C.backlight(); 
	pinMode(PORT_2A, INPUT);
	
	
	lcd_I2C.clear(); 
}

void loop() {
	
	
	nem = analogRead(PORT_2A);
	lcd_I2C.setCursor(0, 0); 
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


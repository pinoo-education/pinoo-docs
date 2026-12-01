---
icon: material/volume-high
---

# Buzzer Modülü Nedir? Nasıl Kullanılır?

![Buzzer Modülü, Pinoo modül tablosunda öne çıkarılmış](../assets/modul-buzzer-modulu.jpg){ width="420" loading=lazy }

### Buzzer modülü nedir?

Buzzer modülü, ses çıkaran bir çıkış modülüdür. Projelerde kısa uyarı sesleri üretmek için kullanılır.

### Ne işe yarar?

* Alarm verir
* Geri bildirim sağlar
* Oyuna veya projeye ses ekler

### Karıştırılabilecek terimler

* **Buzzer** — Elektrik sinyalini sese çeviren parçadır.
* **Dijital çıkış** — Açık-kapalı mantığıyla çalışan kontroldür.

### Nereye takılır?

Buzzer modülü, Pinoo Pi üzerindeki **3-8 arasındaki mor kapılara** takılır. Bu sayfadaki kod buzzer'ın **Kapı 3**'e takıldığını varsayar; başka bir kapı kullanırsan koddaki `PORT_3`'ü değiştir (örneğin `PORT_5`).

![Pinoo Pi Kartı](../assets/pinoo-pi-kart-resmi-2.png){ width="375" loading=lazy }
/// caption
Pinoo Pi Kartı
///
### Arduino IDE kodu

```cpp
//Pinoo Studio

void setup() {
	pinMode(PORT_3, OUTPUT);
}

void loop() {
	digitalWrite(PORT_3, 1);
	delay(1 * 1000);
	digitalWrite(PORT_3, 0);
	delay(1 * 1000);
	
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


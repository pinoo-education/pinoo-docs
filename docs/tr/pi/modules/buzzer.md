---
icon: material/volume-high
---

# Buzzer Modülü Nedir? Nasıl Kullanılır?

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

Buzzer modülü, Pinoo Pi üzerindeki **3-8 arasındaki mor kapılara** takılır.
![Pinoo Pi Kartı](../assets/pinoo-pi-kart-resmi-2.png){ width="375" loading=lazy }
/// caption
Pinoo Pi Kartı
///
### Pinoo Studio ile kullanım

Videodaki adımları izleyerek buzzer'ı çalıştırabilirsin.

[https://drive.google.com/file/d/1X5FJd5xTPK-ykM4IQ4UkVL4LWexzh82i/view?usp=drive_link](https://drive.google.com/file/d/1X5FJd5xTPK-ykM4IQ4UkVL4LWexzh82i/view?usp=drive_link)

### Arduino IDE kodu

```cpp
//Pinoo Studio

void setup() {
	pinMode(3, OUTPUT);
}

void loop() {
	digitalWrite(3, 1);
	delay(1 * 1000);
	digitalWrite(3, 0);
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

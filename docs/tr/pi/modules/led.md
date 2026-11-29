---
icon: material/led-on
---

# LED Modülü Nedir? Nasıl Kullanılır?

### LED modülü nedir?

LED modülü, ışık veren basit bir çıkış modülüdür. Elektrik gelince yanar. Elektrik kesilince söner.

### Ne işe yarar?

* Uyarı verir
* Durum gösterir
* Projeyi daha görünür hale getirir

### Karıştırılabilecek terimler

* **LED** — Işık veren elektronik parçadır.
* **Dijital çıkış** — Açık ya da kapalı gibi çalışan kontroldür.

### Nereye takılır?

LED modülü, Pinoo Pi üzerindeki **3-8 arasındaki mor kapılara** takılır.
![Pinoo Pi Kartı](../assets/pinoo-pi-kart-resmi-2.png){ width="375" loading=lazy }
/// caption
Pinoo Pi Kartı
///
!!! info "Bilgi"

    Mor kapılar dijital modüller içindir. LED de dijital mantıkla çalışır.

### Pinoo Studio ile kullanım

Videodaki adımları izleyerek LED'i yakıp söndürebilirsin.

[https://drive.google.com/file/d/1uCDdcolSupkCA9iKr3SmhSfMpeLNVHmH/view?usp=sharing](https://drive.google.com/file/d/1uCDdcolSupkCA9iKr3SmhSfMpeLNVHmH/view?usp=sharing)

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

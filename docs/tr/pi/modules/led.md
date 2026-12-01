---
icon: material/led-on
---

# LED Modülü Nedir? Nasıl Kullanılır?

![LED Modülü, Pinoo modül tablosunda öne çıkarılmış](../assets/modul-led-modulu.jpg){ width="420" loading=lazy }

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

LED modülü, Pinoo Pi üzerindeki **3-8 arasındaki mor kapılara** takılır. Bu sayfadaki kod LED'in **Kapı 3**'e takıldığını varsayar; başka bir kapı kullanırsan koddaki `PORT_3`'ü değiştir (örneğin `PORT_5`).

![Pinoo Pi Kartı](../assets/pinoo-pi-kart-resmi-2.png){ width="375" loading=lazy }
/// caption
Pinoo Pi Kartı
///
!!! info "Bilgi"

    Mor kapılar dijital modüller içindir. LED de dijital mantıkla çalışır.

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


---
icon: material/motion-sensor
---

# Hareket Sensörü Nedir? Nasıl Kullanılır?

![Hareket Sensörü, Pinoo modül tablosunda öne çıkarılmış](../assets/modul-hareket-sensoru.jpg){ width="420" loading=lazy }

### Hareket sensörü nedir?

Hareket sensörü, bir ortamda hareket olup olmadığını algılar. Bu modülün diğer adı çoğu zaman **PIR sensörü**dür.

### Ne işe yarar?

* Hareket algılar
* Otomatik ışık sistemi kurar
* Güvenlik ve uyarı projelerinde kullanılır

### Karıştırılabilecek terimler

* **PIR** — Isı değişimini algılayan hareket sensörüdür.
* **Kızılötesi** — Gözle görülmeyen ısıya yakın ışık türüdür.
* **Dijital değer** — `1` hareket var, `0` hareket yok gibi okunur.

### Nereye takılır?

Hareket sensörü modülü, Pinoo Pi üzerindeki **3-8 arasındaki mor kapılara** takılır. Bu sayfadaki kod sensörün **Kapı 3**'e takıldığını varsayar. Hareket algılanınca yanacak bir **LED modülünü Kapı 4**'e tak.

![Pinoo Pi Kartı](../assets/pinoo-pi-kart-resmi-2.png){ width="375" loading=lazy }
/// caption
Pinoo Pi Kartı
///
### Arduino IDE kodu

```cpp
//Pinoo Studio

void setup() {
	pinMode(PORT_3, INPUT);
	pinMode(PORT_4, OUTPUT);
}

void loop() {
	if((digitalRead(PORT_3) == 1)) {
		digitalWrite(PORT_4, 1);
	} else {
		digitalWrite(PORT_4, 0);
	}
	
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


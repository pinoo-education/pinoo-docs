---
icon: material/motion-sensor
---

# Hareket Sensörü Nedir? Nasıl Kullanılır?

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

Hareket sensörü modülü, Pinoo Pi üzerindeki **3-8 arasındaki mor kapılara** takılır.
![Pinoo Pi Kartı](../assets/pinoo-pi-kart-resmi-2.png){ width="375" loading=lazy }
/// caption
Pinoo Pi Kartı
///
### Pinoo Studio ile kullanım

Videodaki örnekte hareket algılandığında LED yakmayı deneyebilirsin.

[https://drive.google.com/file/d/1RffMHQqGkLkyTUMNlknQAyAuGU_sC3-K/view?usp=drive_link](https://drive.google.com/file/d/1RffMHQqGkLkyTUMNlknQAyAuGU_sC3-K/view?usp=drive_link)

### Arduino IDE kodu

```cpp
//Pinoo Studio

void setup() {
	pinMode(3, INPUT);
	pinMode(4, OUTPUT);
}

void loop() {
	if((digitalRead(3) == 1)) {
		digitalWrite(4, 1);
	} else {
		digitalWrite(4, 0);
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

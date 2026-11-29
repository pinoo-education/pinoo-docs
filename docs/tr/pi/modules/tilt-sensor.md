---
icon: material/angle-acute
---

# Eğim & Darbe Sensörü Nedir? Nasıl Kullanılır?

### Eğim ve darbe sensörü nedir?

Bu sensör eğilmeyi, sarsıntıyı ya da darbeyi algılar. Yani bir şey sallandı mı, devrildi mi, çarptı mı anlayabilirsin.

### Ne işe yarar?

* Düşme algılar
* Sarsıntı tespit eder
* Hareketli projelerde durum bilgisi verir

### Karıştırılabilecek terimler

* **Eğim** — Sensörün yön değiştirmesidir.
* **Darbe** — Ani çarpma ya da sarsıntıdır.
* **Dijital değer** — Çoğu zaman `0` ya da `1` olarak okunur.

### Nereye takılır?

Eğim ve darbe sensörü, Pinoo Pi üzerindeki **3-8 arasındaki mor kapılara** takılır.
![Pinoo Pi Kartı](../assets/pinoo-pi-kart-resmi-2.png){ width="375" loading=lazy }
/// caption
Pinoo Pi Kartı
///
### Pinoo Studio ile kullanım

Videodaki örnekte sensör darbe algıladığında LED yakmayı deneyebilirsin.

[https://drive.google.com/file/d/1j2nKdrE042zbroKYWB7gem_jvTOSX-Cd/view?usp=drive_link](https://drive.google.com/file/d/1j2nKdrE042zbroKYWB7gem_jvTOSX-Cd/view?usp=drive_link)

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

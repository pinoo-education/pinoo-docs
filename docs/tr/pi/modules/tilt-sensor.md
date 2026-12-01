---
icon: material/angle-acute
---

# Eğim & Darbe Sensörü Nedir? Nasıl Kullanılır?

![Eğim & Darbe Sensörü, Pinoo modül tablosunda öne çıkarılmış](../assets/modul-egim-darbe-sensoru.jpg){ width="420" loading=lazy }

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

Eğim ve darbe sensörü, Pinoo Pi üzerindeki **3-8 arasındaki mor kapılara** takılır. Bu sayfadaki kod sensörün **Kapı 3**'e takıldığını varsayar. Sensör eğilince yanacak bir **LED modülünü Kapı 4**'e tak.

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


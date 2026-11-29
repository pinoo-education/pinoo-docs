---
icon: material/gesture-tap-button
---

# Buton Modülü Nedir? Nasıl Kullanılır?

### Buton modülü nedir?

Buton modülü, elle kontrol edilen basit bir giriş modülüdür. Basıldığında karta komut gönderir.

### Ne işe yarar?

* Olay başlatır
* Kullanıcıdan komut alır
* Oyun ve etkileşimli projeler kurar

### Karıştırılabilecek terimler

* **Giriş modülü** — Kartın dışarıdan bilgi almasını sağlar.
* **Dijital değer** — Genelde `0` ya da `1` olarak okunur.

### Nereye takılır?

Buton modülü, Pinoo Pi üzerindeki **3-8 arasındaki mor kapılara** takılır.
![Pinoo Pi Kartı](../assets/pinoo-pi-kart-resmi-2.png){ width="375" loading=lazy }
/// caption
Pinoo Pi Kartı
///
### Pinoo Studio ile kullanım

Videodaki adımları izleyerek butona basıldığında bir LED yakabilirsin.

[https://drive.google.com/file/d/1SwnXPZ7iWXf22eRgnJdWxC9zJm9A3J8f/view?usp=drive_link](https://drive.google.com/file/d/1SwnXPZ7iWXf22eRgnJdWxC9zJm9A3J8f/view?usp=drive_link)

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

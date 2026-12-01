---
icon: material/electric-switch
---

# Röle Nedir? Nasıl Kullanılır?

### Röle nedir?

Röle, küçük bir sinyalle daha güçlü cihazları açıp kapatmaya yarar.

Yani karttan gelen zayıf komutla dışarıdaki başka bir sistemi kontrol edebilirsin.

### Ne işe yarar?

* Lamba kontrolü
* Fan kontrolü
* Otomasyon projeleri

### Karıştırılabilecek terimler

* **Röle** — Elektrikli anahtar gibi çalışan parçadır.
* **Anahtarlama** — Açma ve kapama işlemidir.
* **Elektromıknatıs** — Elektrik gelince mıknatıs gibi davranan yapıdır.

### Nereye takılır?

Röle modülü, Pinoo Pi üzerindeki **mor-yeşil kapılara** takılır. Bu sayfadaki kod rölenin **Kapı 3**'e takıldığını varsayar.

![Pinoo Pi Kartı](../assets/pinoo-pi-kart-resmi-2.png){ width="375" loading=lazy }
/// caption
Pinoo Pi Kartı
///
!!! warning "Dikkat"

    Röle ile yüksek güç içeren sistemlerde çalışırken mutlaka dikkatli ol. Gerekirse bir öğretmen ya da uzman desteği al.

### Pinoo Studio ile kullanım

Röle çıkışını açıp kapatarak bağlı cihazı kontrol edebilirsin.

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


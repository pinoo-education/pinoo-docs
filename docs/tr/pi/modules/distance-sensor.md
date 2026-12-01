---
icon: material/ruler
---

# Ultrasonik Mesafe Sensörü Nedir? Nasıl Kullanılır?

### Ultrasonik mesafe sensörü nedir?

Bu sensör bir nesnenin ne kadar uzakta olduğunu ölçer. Bunu ses dalgalarıyla yapar.

### Ne işe yarar?

* Engel algılar
* Mesafe ölçer
* Robot projelerinde yön bulmaya yardım eder

### Karıştırılabilecek terimler

* **Ultrasonik** — İnsan kulağının duyamadığı yüksek frekanslı sestir.
* **Trigger** — Sensörün sesi gönderdiği uçtur.
* **Echo** — Geri dönen sesi okuyan uçtur.

### Nereye takılır?

Ultrasonik mesafe sensörü, Pinoo Pi üzerindeki **3 ve 8 numaralı mor-yeşil kapılara** takılır. Bu sayfadaki kod sensörün **Kapı 8**'e takıldığını varsayar (iki sinyal pini olan kapı). Ölçülen mesafe **Seri Monitör**'de görünür.
![Pinoo Pi Kartı](../assets/pinoo-pi-kart-resmi-2.png){ width="375" loading=lazy }
/// caption
Pinoo Pi Kartı
///
### Arduino IDE kodu

```cpp
//Pinoo Studio

 float getDistance(int trig, int echo)
 {
     digitalWrite(trig, LOW);
     delayMicroseconds(2);
     digitalWrite(trig, HIGH);
     delayMicroseconds(10);
     digitalWrite(trig, LOW);
     return pulseIn(echo, HIGH, 30000) / 58.0;
  }

float mesafe;

void setup() {
	Serial.begin(115200);
	pinMode(PORT_8A, OUTPUT);  // trig: Kapı 8
	pinMode(PORT_8B, INPUT);   // echo: Kapı 8
}

void loop() {
	mesafe = getDistance(PORT_8A, PORT_8B);
	Serial.println((String("Mesafe: ") + String(mesafe)));
	delay(0.3 * 1000);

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


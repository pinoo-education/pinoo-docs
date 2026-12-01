---
icon: material/ruler
---

# What Is the Ultrasonic Distance Sensor? How Do You Use It?

### What is the ultrasonic distance sensor?

This sensor measures how far away an object is. It does this with sound waves.

### What does it do?

* Detects obstacles
* Measures distance
* Helps robots find their way

### Words you might mix up

* **Ultrasonic** — High-pitched sound that human ears can't hear.
* **Trigger** — The pin the sensor sends the sound from.
* **Echo** — The pin that reads the sound coming back.

### Where does it plug in?

The ultrasonic distance sensor plugs into the **purple-green ports 3 and 8** on the Pinoo Pi. The code on this page assumes the sensor is plugged into **Port 8** (the port with two signal pins). The measured distance appears in the **Serial Monitor**.
![Pinoo Pi board](../assets/pinoo-pi-kart-resmi-2.png){ width="375" loading=lazy }
/// caption
Pinoo Pi board
///
### Arduino IDE code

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
	pinMode(PORT_8A, OUTPUT);  // trig: Port 8
	pinMode(PORT_8B, INPUT);   // echo: Port 8
}

void loop() {
	mesafe = getDistance(PORT_8A, PORT_8B);
	Serial.println((String("Distance: ") + String(mesafe)));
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

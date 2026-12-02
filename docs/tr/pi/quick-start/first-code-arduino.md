---
icon: material/code-braces
---

# 5. Arduino IDE ile İlk Kod

Bloklarla yaptığın işi şimdi **yazarak** yapacağız. Arduino IDE, Pinoo OS'ta hazır kurulu gelir. Modüller 4. adımdaki gibi kalsın: **buton Kapı 3**'te, **LED Kapı 4**'te.

## Kod nasıl çalışır?

* **`setup()`**: Kart açılınca **yalnız bir kez** çalışır. Hazırlık burada yapılır.
* **`loop()`**: Ardından **durmadan, tekrar tekrar** çalışır. Asıl iş burada yapılır.

## Kodu yaz

<div class="pinoo-steps" markdown>

### Arduino IDE'yi aç

Pinoo OS masaüstünden ya da Pinoo Welcome ekranından **Arduino IDE**'yi aç.

### Kartı seç

**Araçlar > Kart** menüsünden **Pinoo Pi Hat** kartını seç. **Upload Method** (Yükleme Yöntemi) **Raspberry Pi Hat** olmalı.

![Arduino IDE'de Araçlar menüsü: Kart "Pinoo Pi Hat", Upload Method "Raspberry Pi Hat"](../assets/pi-arduino-kart-menusu.png){ width="640" loading=lazy }

### Kodu yapıştır

Yeni bir sayfa aç (**Dosya > Yeni**), içindekileri sil ve şu kodu yapıştır:

```cpp title="ButonluLed.ino"
// Kapı adları (PORT_3, PORT_4...) Pinoo Pi'nin kart tanımından gelir.

void setup() {
  pinMode(PORT_3, INPUT);    // Buton Kapı 3'te
  pinMode(PORT_4, OUTPUT);   // LED Kapı 4'te
}

void loop() {
  if (digitalRead(PORT_3) == 1) {   // Eğer butona basılıysa...
    digitalWrite(PORT_4, 1);        // ...LED'i yak
  } else {                          // Değilse...
    digitalWrite(PORT_4, 0);        // ...LED'i söndür
  }
  delay(20);
}
```
![Arduino IDE'de ButonluLed kodu ve "Derleme tamamlandı" çıktısı](../assets/pi-arduino-kod-derleme.png){ width="640" loading=lazy }


### Yükle

**✓ Doğrula** ve ardından **→ Yükle** düğmelerine bas.

</div>

!!! info "PORT_3 ne demek?"
    Pinoo Pi'de her kapının kodda bir adı vardır: `PORT_1` … `PORT_8`. İki pinli kapılarda ikinci pin `B` ile gösterilir (örneğin `PORT_8B`). Modülü başka bir kapıya takarsan koddaki adı da değiştir. Tam liste için [Pinoo Pi Kart Şeması](../modules/board-map.md) sayfasına bak.

## Ne olmalı?

Butona bastığında LED **yanmalı**, bıraktığında **sönmeli**, tıpkı bloklarla yaptığın gibi. :bulb:

Tebrikler, Pinoo Pi ile hem bloklarla hem yazarak kod yazdın! :trophy:

## Sırada ne var?

<div class="grid cards" markdown>

-   :material-toy-brick-outline:{ .lg } **Modüller**

    ***

    Işık, ses, mesafe, sıcaklık... Her modülün kullanımı.

    [:octicons-arrow-right-24: Modüllerin Kullanımı](../modules/board-map.md)

-   :material-palette:{ .lg } **Dahili bileşenler**

    ***

    RGB LED, buzzer, motorlar ve IR alıcı.

    [:octicons-arrow-right-24: Dahili Bileşenler](../onboard/rgb-led.md)

-   :material-cloud-outline:{ .lg } **IoT**

    ***

    Pinoo Pi'nin verilerini iot.pinoo.io'da gör.

    [:octicons-arrow-right-24: iot.pinoo.io ile Kullanım](../iot/use-with-iot-pinoo-io.md)

</div>

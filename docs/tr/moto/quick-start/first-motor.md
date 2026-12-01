---
icon: material/engine
---

# 6. İlk Motorun

Pinoo Moto'nun en güçlü yanı motorlar. Şimdi bir **DC motoru** ileri ve geri döndüreceğiz.

!!! danger "Motorlar USB'den çalışmaz"

    USB kablosu yalnız kartın kendisini çalıştırır. Motorları döndürmek için **VM1 / VM2** girişine harici güç (örneğin 4 × AA pil yuvası) bağlaman gerekir.

## Bağlantı

<div class="pinoo-steps" markdown>

### Motoru tak

DC motorun kablosunu kartın sağ üst köşesindeki, üzerinde **M1A** yazan beyaz sokete tak. Bu soket kodda `MOTOR1` adıyla kullanılır.

![Pinoo Moto kartında motor çıkışları vurgulanmış](../assets/moto-kart-dc-motor-cikislari.jpg){ width="460" }

### Harici gücü bağla

Pil yuvasının **kırmızı (+)** kablosunu **VM1**'e, **siyah (−)** kablosunu **GND**'ye vida ile bağla. Vidaları küçük bir tornavidayla sık.

!!! warning "Kabloları ters bağlama"

    Kırmızı her zaman **VM1**'e, siyah her zaman **GND**'ye. Emin değilsen bir yetişkinden yardım iste.

### Kartı bilgisayara tak

USB kablosunu da tak. Kod yüklenirken ikisi birlikte takılı kalabilir.

</div>

## Kodu yaz ve yükle

```cpp title="IlkMotor.ino"
#include <Pinoo.h>

Pinoo_DcMotor motor(MOTOR1);   // Sağ üstteki M1A soketi

void setup() {
  motor.begin();
}

void loop() {
  motor.setSpeed(200);    // İleri (0 ile 255 arası hız)
  delay(2000);            // 2 saniye

  motor.stop();           // Dur
  delay(1000);

  motor.setSpeed(-200);   // Geri (eksi sayı = ters yön)
  delay(2000);

  motor.stop();
  delay(1000);
}
```

!!! info "Hız nasıl verilir?"

    `setSpeed(200)` motoru ileri döndürür. Sayı ne kadar büyükse o kadar hızlıdır (en fazla 255). **Eksi** bir sayı (`-200`) motoru **geri** döndürür. `stop()` motoru durdurur.

## Ne olmalı?

Motor 2 saniye ileri döner, 1 saniye durur, 2 saniye geri döner, 1 saniye durur ve bu tekrar eder. :gear:

Tebrikler, Pinoo Moto ile ilk motorunu döndürdün! :partying_face: Artık robot araba yapmaya bir adım yakınsın.

## Bir sorun mu çıktı?

??? question "Motor hiç dönmüyor"

    * VM1'e harici güç bağlı mı? Pillerin dolu olduğundan emin ol.
    * Motor gerçekten **M1A** soketine mi takılı? Başka bir sokete taktıysan kodda o soketin adını yaz ([Motor Kanal Haritası](../motors/channel-map.md)).
    * Kart olarak **Pinoo Moto** seçili mi?

??? question "Motor ters yöne dönüyor"

    Sorun değil! Motorun iki kablosunun yerini değiştir ya da koddaki hızların işaretini ters çevir (`200` yerine `-200`).

## Sırada ne var?

<div class="grid cards" markdown>

-   :material-engine-outline:{ .lg } **Motorlar**

    ***

    Step motor, servo ve 8 motora kadar kanal haritası.

    [:octicons-arrow-right-24: Motorların Kullanımı](../motors/index.md)

-   :material-toy-brick-outline:{ .lg } **Modüller**

    ***

    Işık, ses, mesafe, sıcaklık... Her modülün kullanımı.

    [:octicons-arrow-right-24: Modüllerin Kullanımı](../modules/led.md)

-   :material-car-side:{ .lg } **Robot araba**

    ***

    Bluetooth ile telefondan sürülen 4x4 araba projesi.

    [:octicons-arrow-right-24: Bluetooth Kumandalı 4x4 Araba](../projects/bluetooth-4x4-car.md)

</div>

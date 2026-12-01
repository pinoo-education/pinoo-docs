---
icon: material/puzzle
---

# 5. İlk Modülün

Şimdi karta **bir LED ve bir buton** takacağız. Butona bastığın sürece LED yanacak, bıraktığında sönecek. Tıpkı bir zil gibi!

## Modül nasıl takılır?

1. Kablonun bir ucunu **modüle**, diğer ucunu **kartın kapısına** tak.
2. Ucun üzerindeki küçük tırnak tek yönde girer. **"Klik"** sesini duyana kadar it.
3. Çıkarırken tırnağa bastır ve öyle çek. Kablodan zorla çekme.

!!! warning "Modülleri takarken kartın kablosunu çıkar"

    Modül takıp çıkarmadan önce kartın USB kablosunu çıkarmak en güvenlisidir. İşin bitince kabloyu geri tak.

## Bağlantı

* LED modülünü **Kapı 1**'e tak.
* Buton modülünü **Kapı 2**'ye tak.

```mermaid
flowchart LR
  B["Buton<br/>Kapı 2"] -- "basıldı mı?" --> E["Pinoo Moto<br/>karar verir"]
  E -- "yak / söndür" --> L["LED<br/>Kapı 1"]
```

## Kodu yaz ve yükle

```cpp title="ButonluLed.ino"
#include <Pinoo.h>

Pinoo_Button buton(DOOR2);   // Buton Kapı 2'de
Pinoo_Led led(DOOR1);        // LED Kapı 1'de

void setup() {
  buton.begin();
  led.begin();
}

void loop() {
  if (buton.isPressed()) {   // Eğer butona basılıysa...
    led.turnOn();            // ...LED'i yak
  } else {                   // Değilse...
    led.turnOff();           // ...LED'i söndür
  }
}
```

**Doğrula** :material-check: ve **Yükle** :material-arrow-right: düğmelerine bas.

!!! info "DOOR1 ne demek?"

    **DOOR**, İngilizcede **kapı** demektir. `DOOR1` "Kapı 1" anlamına gelir. Modülü başka bir kapıya takarsan koddaki numarayı da değiştir.

## Ne olmalı?

Butona bastığında LED **yanmalı**, bıraktığında **sönmeli**. :bulb:

Tebrikler! Artık kartın etrafındaki dünyayı **algılayan** (buton) ve ona **tepki veren** (LED) bir program yaptın.

## Kendin dene

??? example "Meydan okuma: Ters çalışan buton"

    Butona basınca LED **sönsün**, bırakınca **yansın**. İpucu: `turnOn` ve `turnOff` satırlarının yerini değiştir.

??? question "Derleme hatası E01, E02 ya da E13"

    Modülü uygun olmayan bir kapıya tanımlamışsın. Kapı 1 ve 2 dijital, Kapı 3 analog, Kapı 4 I2C'dir. LED ve buton için `DOOR1` ya da `DOOR2` kullan.

[:material-arrow-right-circle: Sıradaki adım: 6. İlk Motorun](first-motor.md){ .md-button .md-button--primary }

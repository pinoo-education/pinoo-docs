---
icon: material/puzzle
---

# 7. Metin Kodla Modül

Kartının kendi ışıklarını yaktın. Şimdi karta **bir modül takacağız**. Önce bir LED'i yanıp söndüreceğiz, sonra bir butonla kontrol edeceğiz.

## Modül nasıl takılır?

Her modülün bir kablosu var. Kablonun iki ucu da telefon kablosu ucuna benzer.

1. Kablonun bir ucunu **modüle**, diğer ucunu **kartın kapısına** tak.
2. Ucun üzerindeki küçük tırnak yukarı ya da aşağı bakar, tek yönde girer. **"Klik"** sesini duyana kadar it.
3. Çıkarırken tırnağa bastır ve öyle çek. Kablodan zorla çekme.

!!! warning "Modülleri takarken kartın kablosunu çıkar"

    Modül takıp çıkarmadan önce kartın USB kablosunu çıkarmak en güvenlisidir. İşin bitince kabloyu geri tak.

## Proje 1: Yanıp sönen LED :material-led-on:

<div class="grid" markdown>

<div markdown>

**Gerekenler**

* LED modülü
* 1 modül kablosu

**Bağlantı**

LED modülünü **Kapı 1**'e tak. Kapı 1 mor renklidir, yani aç/kapa işleri içindir.

</div>

```mermaid
flowchart LR
  K["Pinoo ESP32<br/>Kapı 1"] -- kablo --> L["LED modülü"]
```

</div>

Yeni bir kod sayfası aç ve şunu yapıştır:

```cpp title="YanipSonenLed.ino"
#include <Pinoo.h>

Pinoo_Led led(DOOR1);   // LED modülü Kapı 1'de

void setup() {
  led.begin();          // LED'i hazırla
}

void loop() {
  led.turnOn();         // LED'i yak
  delay(500);           // yarım saniye bekle
  led.turnOff();        // LED'i söndür
  delay(500);
}
```

**Doğrula** :material-check: ve **Yükle** :material-arrow-right: düğmelerine bas. LED yarım saniyede bir yanıp sönmeli. :bulb:

!!! info "DOOR1 ne demek?"

    **DOOR**, İngilizcede **kapı** demektir. `DOOR1` "Kapı 1" anlamına gelir. LED'i başka bir kapıya takarsan koddaki numarayı da değiştir: `DOOR2`, `DOOR3`…

## Proje 2: Butona basınca LED yansın :material-gesture-tap-button:

Şimdi LED'i bir butonla kontrol edelim. Butona bastığın sürece LED yanacak, bıraktığında sönecek. Tıpkı bir zil gibi!

**Bağlantı:** LED modülü **Kapı 1**'de kalsın. Buton modülünü **Kapı 2**'ye tak.

```mermaid
flowchart LR
  B["Buton<br/>Kapı 2"] -- "basıldı mı?" --> E["Pinoo ESP32<br/>karar verir"]
  E -- "yak / söndür" --> L["LED<br/>Kapı 1"]
```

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

!!! info "if ve else ne demek?"

    `if` **"eğer"**, `else` **"değilse"** demektir. Kod şöyle düşünür: *"Eğer butona basılıysa LED'i yak, değilse söndür."* Bu kontrolü saniyede binlerce kez yapar. Bu yüzden butona bastığın anda LED yanar.

## Kendin dene

??? example "Meydan okuma 1: Ters çalışan buton"

    Butona basınca LED **sönsün**, bırakınca **yansın**. İpucu: `turnOn` ve `turnOff` satırlarının yerini değiştir.

??? example "Meydan okuma 2: Aç-kapa düğmesi"

    Butona her bastığında LED'in durumu değişsin: bir basışta yansın, bir sonrakinde sönsün. İpucu: `led.toggle()` LED'in durumunu tersine çevirir. Butona basınca `toggle()` çağır, sonra parmağını kaldırana kadar bekle:

    ```cpp
    void loop() {
      if (buton.isPressed()) {
        led.toggle();                  // durumu tersine çevir
        while (buton.isPressed()) {}   // butonu bırakana kadar bekle
        delay(50);
      }
    }
    ```

??? example "Meydan okuma 3: Renkli zil"

    6. adımdaki renkli ışıkları da kullan: butona basınca kartın ışıkları **yeşil**, bırakınca **kırmızı** yansın. İki kodu birleştirmen gerekecek!

## Tebrikler! :trophy:

Pinoo ESP32 ile ilk projelerini yaptın. Artık:

* :material-check-circle:{ .pinoo-ok } Arduino IDE'yi kurmayı,
* :material-check-circle:{ .pinoo-ok } kartı bilgisayara bağlamayı,
* :material-check-circle:{ .pinoo-ok } kod yazıp karta yüklemeyi,
* :material-check-circle:{ .pinoo-ok } modül takıp kullanmayı biliyorsun.

## Sırada ne var?

<div class="grid cards" markdown>

-   :material-puzzle-outline: **Diğer modüller**

    ---

    Buzzer, ışık sensörü, mesafe sensörü ve daha fazlası.

    [:octicons-arrow-right-24: Modüllerin kullanımı](../modules/led.md)

-   :material-map-outline: **Kart şeması**

    ---

    Hangi modül hangi kapıya takılır, tam liste.

    [:octicons-arrow-right-24: Pinoo ESP32 Kart Şeması](../basics/board-map.md)

-   :material-wifi: **İnternete bağlan**

    ---

    Kartını Wi-Fi'ye bağla, verilerini iot.pinoo.io'da gör.

    [:octicons-arrow-right-24: Wi-Fi bağlantısı](../iot-projects/wifi-provisioning.md)

</div>

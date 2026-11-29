---
icon: material/bluetooth
---

# Bluetooth Nedir & Nasıl Kullanılır?

Pinoo Moto'nun üzerinde dahili bir Bluetooth modülü (**JDY-23**, BLE) vardır. Telefonundaki **Pinoo Kontrol Merkezi** uygulamasıyla kartına kablosuz bağlanıp arabanı sürebilir ya da kendi kodunla veri alışverişi yapabilirsin. Ek bir kablo ya da modül gerekmez.

![Bluetooth modülü, Pinoo modül tablosunda öne çıkarılmış](../assets/moto-modul-bluetooth-modulu.jpg)

***

## 1. Donanım ve Pin Yapısı

Bu bileşen Pinoo Moto kartı üzerinde doğrudan donanıma bağlıdır. Bu sayede harici bir RJ11 bağlantısına ihtiyacın olmaz.

| Özellik                   | Açıklama / Konum       |
| ------------------------- | ---------------------- |
| **Pinoo Moto Bağlantısı** | Dahili (Kart Üzerinde) |
| **Modül**                 | JDY-23 (BLE)           |
| **Pin**                   | D0 / D1 (seri hat)     |

Kartın sol alt tarafında, Type-C girişinin yanındaki **mavi küçük kart** JDY-23 Bluetooth modülüdür:

![Pinoo Moto kartında JDY-23 Bluetooth modülü vurgulanmış](../assets/moto-kart-bluetooth-jdy23.jpg)

### Veri Akış Diyagramı

```mermaid
graph LR
    PinooCard["Pinoo Moto (Dahili)"] -->|"Dahili (EXT BT CEE)"| Modul["Bluetooth Modülü"]
```

### Telefonla Bağlanma (Pinoo Kontrol Merkezi)

Telefonuna **Pinoo Kontrol Merkezi** uygulamasını kur. Kartta bir araç (örneğin 4x4 araba) yazılımının yüklü olması gerekir.

<div class="pinoo-steps" markdown>

### Kartı çalıştır

Pinoo Moto'yu USB ya da harici güçle çalıştır. Bluetooth modülü kendi kendine yayına başlar. Eşleştirme şifresi yoktur.

### Uygulamada Bluetooth bağlantısını aç

Uygulamayı aç ve ana ekrandan bir araç (örneğin **PinooBot Kontrolü**) seç. Bluetooth bağlantısı ekranı açılır.

### Kart türünü seç

**Pinoo Kart Seçimi** bölümünden **Moto**'yu seç, sonra **Pinoo Kart Ara**'ya bas.

### Kartı bul ve bağlan

Liste kısa sürede **JDY-23 (Pinoo Kart)** adıyla dolar. **Hızlı Bağlan**'a bas.

### Sür

Bağlanınca kontrol ekranı açılır: **Yön** çubuğuyla sağa ve sola, **Gaz / Fren** çubuğuyla ileri ve geri gidersin. Ortada **LED** düğmesi ve **Vites 1–4** vardır. Sağ üstteki güç düğmesi bağlantıyı keser.

</div>

Bağlanma ve bağlantı kesilme anında kartta kısa bir melodi çalar. Bu melodi kartta çalışan koda bağlıdır: 4x4 araba örneği çalıyorsa duyarsın, kendi kodunda bu komutları karşılamıyorsan çalmaz.

!!! info "Bilgi"

    Şu an Moto için **yalnızca PinooBot Kontrolü** (gamepad) çalışır. LED, Buzzer, RGB ve sensör araçları, Moto için canlı yazılım hazırlanınca açılacak.

!!! warning "Dikkat"

    Bluetooth modülü, bilgisayarla konuşmak için kullanılan seri hattı (D0 / D1) paylaşır. Kod yüklerken Seri Monitör'ü kapat. Telefondan gelen veriler Seri Monitör'e de düşebilir.

***

## 2. Pinoo SDK ile Kullanım (Arduino C++)

Aşağıdaki kod, bu bileşenin **Pinoo SDK** ile temel kullanımını gösteren kontrol uygulamasıdır.

!!! info "Bilgi"

    Pinoo Kontrol Merkezi komutları `#` karakteriyle bitirir (örn. `A40#`, `RON#`). Kendi kodunda bu uygulamayla konuşacaksan veriyi `#`'e kadar oku. Aşağıdaki örnek ise satır sonuna kadar okur ve herhangi bir Bluetooth seri terminal uygulamasıyla denenebilir.

```cpp
/**
 * @file Bluetooth.ino
 * @brief Bilingual (TR/EN) example for Pinoo Bluetooth module.
 * 
 * Bu örnek kart üzerindeki özel sokete bağlı Bluetooth modülünün kullanımını gösterir.
 * This example demonstrates usage of the Bluetooth module connected to the dedicated on-board socket.
 */

#include <Pinoo.h>

// Bluetooth modülü (Donanımsal RX/TX soketini kullanır)
// Bluetooth module (Uses the dedicated on-board RX/TX socket)
Pinoo_Bluetooth bluetooth;

Pinoo_Led led(DOOR1); // Örnek olarak Door 1'e bir LED bağladık / Connected a LED to Door 1

void setup() {
  bluetooth.begin(9600); // Bluetooth iletişimini başlat / Start Bluetooth
  led.begin();
}

void loop() {
  // Bluetooth'tan veri gelip gelmediğini kontrol et / Check if data is received
  if (bluetooth.available()) {
    String cmd = bluetooth.readString(); // Satır sonuna kadar oku / Read line
    
    // Gelen komuta göre LED'i aç/kapat
    // Turn LED on/off depending on the received command
    if (cmd == "AC" || cmd == "ON") {
      led.turnOn();
      bluetooth.println("LED acildi / LED turned ON");
    } 
    else if (cmd == "KAPAT" || cmd == "OFF") {
      led.turnOff();
      bluetooth.println("LED kapatildi / LED turned OFF");
    }
  }
}
```

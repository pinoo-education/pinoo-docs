---
icon: material/rocket-launch
---

# Pinoo ESP32 ile Hızlı Başlangıç

Merhaba! :wave: Bu kılavuzda Pinoo ESP32 kartını kutusundan çıkarıp **ilk kodunu çalıştıracaksın**. Hiçbir şey bilmene gerek yok. Her adımı birlikte, yavaş yavaş yapacağız.

Kılavuzun sonunda kartının ışıkları senin yazdığın kodla renk renk yanacak. Sonra karta bir LED takıp butonla yakmayı öğreneceksin.

!!! tip "Ne kadar sürer?"

    Hepsi yaklaşık **30-45 dakika**. En uzun kısım programların bilgisayara inmesi. O sırada bir bardak su içebilirsin :blush:

## Neye ihtiyacın var?

<div class="grid cards" markdown>

-   :material-developer-board:{ .lg } **Pinoo ESP32 kartı**

    Kutudan çıkan kart. Ortasında altın renkli bir kare (ESP32) var.

-   :material-usb:{ .lg } **micro-USB kablo**

    Telefon şarj kablosuna benzer. **Veri taşıyabilen** bir kablo olmalı (sadece şarj eden kablolar çalışmaz).

-   :material-laptop:{ .lg } **Bilgisayar**

    Windows, macOS ya da Linux olabilir. İnternete bağlı olmalı.

-   :material-lightbulb-on-outline:{ .lg } **LED ve buton modülü** *(5. adım için)*

    Pinoo setinden çıkan küçük modüller ve kabloları.

</div>

## Yol haritası

Beş adımda ilerleyeceğiz. Her adımın sonunda bir sonrakine geçmek için bir bağlantı var.

```mermaid
flowchart LR
  A["1. Kartını tanı"] --> B["2. Programları kur"]
  B --> C["3. Kartı bağla"]
  C --> D["4. İlk kodu yükle"]
  D --> E["5. Modül tak"]
```

| Adım | Ne yapacaksın? | Süre |
| --- | --- | --- |
| [1. Kartını Tanı](meet-the-board.md) | Kartın üzerindeki parçaları ve renkli kapıları öğreneceksin. | 5 dk |
| [2. Programları Kur](install.md) | Kod yazacağın programı (Arduino IDE) ve Pinoo paketini kuracaksın. | 15 dk |
| [3. Kartı Bilgisayara Bağla](connect.md) | Kartı kabloyla bağlayıp bilgisayarın onu tanımasını sağlayacaksın. | 5 dk |
| [4. İlk Kodunu Yükle](first-code.md) | Kartın ışıklarını renk renk yakan ilk kodunu yükleyeceksin. | 10 dk |
| [5. İlk Modülünü Tak](first-module.md) | Bir LED modülü takıp butonla yakacaksın. | 10 dk |

## Küçük sözlük

Kılavuzda bu kelimeleri sık göreceksin. Merak etme, hepsi basit:

| Kelime | Ne demek? |
| --- | --- |
| **Kod** | Karta ne yapacağını söyleyen yazı. Bir yemek tarifine benzer: adım adım ne yapılacağını anlatır. |
| **Yüklemek** | Yazdığın kodu kabloyla karta göndermek. |
| **Modül** | Karta takılan küçük parça: LED, buton, sensör gibi. |
| **Kapı** | Kartın kenarındaki renkli, numaralı prizler. Modüller kabloyla bunlara takılır. |
| **LED** | Elektrik verince yanan küçük ışık. |

[:material-arrow-right-circle: Hadi başlayalım: 1. Kartını Tanı](meet-the-board.md){ .md-button .md-button--primary }

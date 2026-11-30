---
icon: material/rocket-launch
---

# Pinoo ESP32 ile Hızlı Başlangıç

Merhaba! :wave: Bu kılavuzda Pinoo ESP32 kartını kutusundan çıkarıp **ilk kodunu çalıştıracaksın**. Hiçbir şey bilmene gerek yok. Her adımı birlikte, yavaş yavaş yapacağız.

Önce **bloklarla** kodlayacağız: yapboz parçası gibi blokları sürükleyip bırakarak kartının ışıklarını yakacak, sonra bir LED'i butonla kontrol edeceksin. Bloklarda rahatladığında, istersen **yazarak kodlamaya** (Arduino IDE) geçeceğiz.

!!! tip "Ne kadar sürer?"

    Bloklarla ilk iki adım yaklaşık **20-30 dakika**. Arduino IDE bölümü bir 30-45 dakika daha sürer; en uzun kısmı programların bilgisayara inmesi. O sırada bir bardak su içebilirsin :blush:

## Neye ihtiyacın var?

<div class="grid cards" markdown>

-   :material-developer-board:{ .lg } **Pinoo ESP32 kartı**

    Kutudan çıkan kart. Ortasında altın renkli bir kare (ESP32) var.

-   :material-usb:{ .lg } **micro-USB kablo**

    Telefon şarj kablosuna benzer. **Veri taşıyabilen** bir kablo olmalı (sadece şarj eden kablolar çalışmaz).

-   :material-laptop:{ .lg } **Bilgisayar**

    Windows, macOS ya da Linux olabilir. İnternete bağlı olmalı.

-   :material-lightbulb-on-outline:{ .lg } **LED ve buton modülü** *(3. ve 7. adım için)*

    Pinoo setinden çıkan küçük modüller ve kabloları.

</div>

## Yol haritası

Her adımın sonunda bir sonrakine geçmek için bir bağlantı var. İlk üç adım **bloklarla**, sonraki dört adım **yazarak kodlama** içindir.

```mermaid
flowchart LR
  A["1. Kartını tanı"] --> B["2. Bloklarla ilk kod"]
  B --> C["3. Bloklarla modül"]
  C -. "bir sonraki seviye" .-> D["4-7. Arduino IDE ile<br/>yazarak kodlama"]
```

**Bloklarla kodlama** (pinoocode.com ya da Pinoo Studio)

| Adım | Ne yapacaksın? | Süre |
| --- | --- | --- |
| [1. Kartını Tanı](meet-the-board.md) | Kartın üzerindeki parçaları ve renkli kapıları öğreneceksin. | 5 dk |
| [2. Bloklarla İlk Kod](blocks.md) | Blokları sürükleyip bırakarak kartın ışıklarını polis arabası gibi yakacaksın. | 10 dk |
| [3. Bloklarla İlk Modül](blocks-module.md) | Bir LED ve buton takıp butona basınca LED'i yakacaksın. | 10 dk |

**Bir sonraki seviye: yazarak kodlama** (Arduino IDE)

| Adım | Ne yapacaksın? | Süre |
| --- | --- | --- |
| [4. Arduino IDE'yi Kur](install.md) | Kod yazacağın programı (Arduino IDE) ve Pinoo paketini kuracaksın. | 15 dk |
| [5. Kartı Bilgisayara Bağla](connect.md) | Arduino IDE'de kartını ve portunu seçeceksin. | 5 dk |
| [6. İlk Metin Kodun](first-code.md) | Kartın ışıklarını renk renk yakan kodu yazıp yükleyeceksin. | 10 dk |
| [7. Metin Kodla Modül](first-module.md) | LED'i ve butonu yazarak kontrol edeceksin. | 10 dk |

## Küçük sözlük

Kılavuzda bu kelimeleri sık göreceksin. Merak etme, hepsi basit:

| Kelime | Ne demek? |
| --- | --- |
| **Kod** | Karta ne yapacağını söyleyen yazı. Bir yemek tarifine benzer: adım adım ne yapılacağını anlatır. |
| **Blok** | Üzerinde bir komut yazan yapboz parçası. Blokları alt alta dizerek kod yaparsın. |
| **Yüklemek** | Hazırladığın kodu kabloyla karta göndermek. |
| **Modül** | Karta takılan küçük parça: LED, buton, sensör gibi. |
| **Kapı** | Kartın kenarındaki renkli, numaralı prizler. Modüller kabloyla bunlara takılır. |
| **LED** | Elektrik verince yanan küçük ışık. |

[:material-arrow-right-circle: Hadi başlayalım: 1. Kartını Tanı](meet-the-board.md){ .md-button .md-button--primary }

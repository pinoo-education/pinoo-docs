---
icon: material/rocket-launch
---

# Pinoo Moto ile Hızlı Başlangıç

Merhaba! :wave: Bu kılavuzda Pinoo Moto kartını kutusundan çıkarıp **ilk kodunu çalıştıracak**, bir modül takacak ve **ilk motorunu döndüreceksin**. Hiçbir şey bilmene gerek yok. Her adımı birlikte, yavaş yavaş yapacağız.

!!! info "Pinoo Studio ve Pinoo Moto"
    Pinoo Moto henüz Pinoo Studio'da (blok kodlama) yok. Bu yüzden bu kılavuzda kodları **Arduino IDE** ile yazarak yükleyeceğiz. Pinoo Moto, Pinoo Studio'ya eklendiğinde bloklarla kodlama adımları da bu kılavuza gelecek.

!!! tip "Ne kadar sürer?"

    Hepsi yaklaşık **45-60 dakika**. En uzun kısmı programların bilgisayara inmesi. O sırada bir bardak su içebilirsin :blush:

## Neye ihtiyacın var?

<div class="grid cards" markdown>

-   :material-developer-board:{ .lg } **Pinoo Moto kartı**

    Kutudan çıkan kart. Üst kenarında dört motor sürücüsü ve beyaz soketler var.

-   :material-usb:{ .lg } **USB-C kablo**

    **Veri taşıyabilen** bir kablo olmalı (sadece şarj eden kablolar çalışmaz).

-   :material-laptop:{ .lg } **Bilgisayar**

    Windows, macOS ya da Linux olabilir. İnternete bağlı olmalı.

-   :material-lightbulb-on-outline:{ .lg } **LED ve buton modülü** *(5. adım için)*

    Pinoo setinden çıkan küçük modüller ve kabloları.

-   :material-engine:{ .lg } **DC motor ve pil yuvası** *(6. adım için)*

    Motoru döndürmek için harici güç gerekir (örneğin 4 × AA pil). USB motorlara yetmez.

</div>

## Yol haritası

| Adım | Ne yapacaksın? | Süre |
| --- | --- | --- |
| [1. Kartını Tanı](meet-the-board.md) | Kartın üzerindeki parçaları ve renkli kapıları öğreneceksin. | 5 dk |
| [2. Arduino IDE'yi Kur](install.md) | Kod yazacağın programı ve Pinoo paketini kuracaksın. | 15 dk |
| [3. Kartı Bilgisayara Bağla](connect.md) | Arduino IDE'de kartını ve portunu seçeceksin. | 5 dk |
| [4. İlk Kodun](first-code.md) | Kartın ışıklarını renk renk yakıp buzzer'ı öttüreceksin. | 10 dk |
| [5. İlk Modülün](first-module.md) | Bir LED'i butonla kontrol edeceksin. | 10 dk |
| [6. İlk Motorun](first-motor.md) | Bir DC motoru ileri ve geri döndüreceksin. | 10 dk |

## Küçük sözlük

| Kelime | Ne demek? |
| --- | --- |
| **Kod** | Karta ne yapacağını söyleyen yazı. Bir yemek tarifine benzer: adım adım ne yapılacağını anlatır. |
| **Yüklemek** | Hazırladığın kodu kabloyla karta göndermek. |
| **Modül** | Karta takılan küçük parça: LED, buton, sensör gibi. |
| **Kapı** | Kartın alt kenarındaki renkli, numaralı prizler. Modüller kabloyla bunlara takılır. |
| **Motor sürücüsü** | Motorlara güç veren ve onları kodla döndüren parça. Pinoo Moto'da dört tane var. |

[:material-arrow-right-circle: Hadi başlayalım: 1. Kartını Tanı](meet-the-board.md){ .md-button .md-button--primary }

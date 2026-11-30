---
icon: material/code-braces
---

# 6. İlk Metin Kodun

Bloklarla yaptığın gibi, kartının üzerindeki iki renkli ışığı yakacağız. Ama bu sefer kodu **yazarak**: ışıklar **kırmızı, yeşil, mavi** sırasıyla yanacak.

## Kod nasıl çalışır?

Her Arduino kodu iki bölümden oluşur. Bunu bir günün düzenine benzetebilirsin:

```mermaid
flowchart LR
  A(["Kart açılır"]) --> B["setup()<br/>Bir kez çalışır<br/><i>Sabah hazırlığı gibi</i>"]
  B --> C["loop()<br/>Sürekli tekrar eder<br/><i>Her gün yaptığın işler gibi</i>"]
  C --> C
```

* **`setup()`**: Kart açılınca **yalnız bir kez** çalışır. Hazırlık yapılır: "ışıkları hazırla" gibi.
* **`loop()`**: Ardından **durmadan, tekrar tekrar** çalışır. Asıl iş burada yapılır: "kırmızı yak, bekle, yeşil yak, bekle…"

## Kodu yaz

Arduino IDE'de yeni bir sayfa aç: **Dosya > Yeni** (**File > New Sketch**). İçindeki her şeyi sil ve aşağıdaki kodu yapıştır. Kod kutusunun sağ üstündeki :material-content-copy: düğmesiyle kopyalayabilirsin.

```cpp title="RenkRenk.ino"
#include <Pinoo.h>   // Pinoo kütüphanesini çağır

// Kartın üzerindeki 2 renkli ışık (RGB LED)
Pinoo_RgbLed isiklar(PINOO_INTERNAL_RGB, 2);

void setup() {
  isiklar.begin();            // Işıkları hazırla
  isiklar.setBrightness(40);  // Parlaklık: 0 (kapalı) ile 255 (çok parlak) arası
}

void loop() {
  isiklar.setColorAll(255, 0, 0);  // Kırmızı yak
  delay(1000);                     // 1 saniye bekle (1000 milisaniye)

  isiklar.setColorAll(0, 255, 0);  // Yeşil yak
  delay(1000);

  isiklar.setColorAll(0, 0, 255);  // Mavi yak
  delay(1000);
}
```

!!! info "// ile başlayan yazılar ne?"

    Bunlar **açıklama**. Kart bunları okumaz, yalnız biz insanlar için yazılır. Kodun ne yaptığını hatırlamana yardım eder.

!!! info "Üç sayı ne anlatıyor?"

    `setColorAll(255, 0, 0)` içindeki üç sayı sırasıyla **kırmızı, yeşil ve mavi** ışığın ne kadar güçlü yanacağını söyler. Her biri 0 ile 255 arasındadır. Boyaları karıştırır gibi ışıkları karıştırırsın!

## Kodu karta yükle

<div class="pinoo-steps" markdown>

### Kaydet

**Dosya > Kaydet** (**File > Save**) ile kodunu kaydet. Adını **RenkRenk** koyabilirsin.

### Doğrula :material-check:

Üst çubuktaki **✓ Doğrula** (**Verify**) düğmesine bas. Arduino IDE kodunda yazım hatası var mı diye bakar.

Alttaki çıktı penceresinde şuna benzer bir yazı görürsen her şey yolunda:

```text
Sketch uses 280416 bytes (21%) of program storage space.
```

İlk seferde bu adım **1-2 dakika** sürebilir. Sonraki seferlerde çok daha hızlıdır.

### Yükle :material-arrow-right:

**→ Yükle** (**Upload**) düğmesine bas. Kod kablo üzerinden kartına gider. Altta yüzdeler artacak:

```text
Writing at 0x00010000... (14 %)
...
Hard resetting via RTS pin...
```

**Hard resetting** yazısını gördüysen yükleme bitti! :tada:

</div>

## Ne olmalı?

Kartının üst kısmındaki iki ışık **kırmızı → yeşil → mavi** sırasıyla yanmalı ve bu sonsuza kadar tekrar etmeli. :red_circle: :green_circle: :blue_circle:

Tebrikler, ilk kodunu yazdın ve karta yükledin! :partying_face:

## Deneyerek öğren

Kodu biraz değiştirip tekrar yükle. Ne olduğunu gör!

??? example "Deney 1: Başka renkler yak"

    Üç sayıyı değiştirerek yeni renkler elde edebilirsin:

    | Renk | Sayılar |
    | --- | --- |
    | :yellow_circle: Sarı | `255, 255, 0` |
    | :orange_circle: Turuncu | `255, 100, 0` |
    | :purple_circle: Mor | `150, 0, 255` |
    | :white_circle: Beyaz | `255, 255, 255` |
    | :black_circle: Kapalı | `0, 0, 0` |

    Örneğin `isiklar.setColorAll(255, 255, 0);` ışıkları sarı yakar.

??? example "Deney 2: Daha hızlı ya da daha yavaş"

    `delay(1000)` içindeki sayıyı değiştir. `delay(200)` ışıkları hızlı hızlı değiştirir, `delay(3000)` her rengi 3 saniye tutar.

??? example "Deney 3: İki ışığa farklı renk"

    `setColorAll` iki ışığı birden boyar. Tek tek boyamak için `setColor` kullan. İlk ışığın numarası **0**, ikincisininki **1**'dir:

    ```cpp
    isiklar.setColor(0, 255, 0, 0);  // 1. ışık kırmızı
    isiklar.setColor(1, 0, 0, 255);  // 2. ışık mavi
    delay(500);
    isiklar.setColor(0, 0, 0, 255);  // yer değiştir
    isiklar.setColor(1, 255, 0, 0);
    delay(500);
    ```

    Bu iki satır grubunu `loop()` içine koyarsan polis arabası ışıkları gibi yanıp söner! :police_car:

## Bir sorun mu çıktı?

??? question "“Failed to connect” ya da “Connecting........” yazıp duruyor"

    Kart, kod alma moduna geçemedi. Şunu dene:

    1. **Yükle** düğmesine bas.
    2. Altta **Connecting…** yazısı görünür görünmez kartın üzerindeki **BOOT** düğmesine basılı tut.
    3. Yüzdeler artmaya başlayınca düğmeyi bırak.

??? question "“Pinoo.h: No such file or directory” hatası"

    Kart olarak **Pinoo ESP32** seçili değil ya da Pinoo paketi kurulmamış. [4. adıma](install.md) ve [5. adımdaki kart seçimine](connect.md) dön.

??? question "Port bulunamadı (“No such file” ya da “port busy”)"

    Kablo çıkmış ya da port değişmiş olabilir. **Araçlar > Port** menüsünden portu yeniden seç. Seri Monitör başka bir pencerede açıksa kapat.

??? question "Yükleme bitti ama ışık yanmıyor"

    Kartın **EN** düğmesine bir kez bas. Kart yeniden başlar ve kod çalışmaya başlar.

[:material-arrow-right-circle: Sıradaki adım: 7. Metin Kodla Modül](first-module.md){ .md-button .md-button--primary }

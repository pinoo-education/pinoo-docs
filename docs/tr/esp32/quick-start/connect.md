---
icon: material/usb
---

# 3. Kartı Bilgisayara Bağla

Şimdi kartını kabloyla bilgisayara bağlayacağız ve Arduino IDE'ye "bu kartla çalışacağız" diyeceğiz.

![Pinoo ESP32 kartını bilgisayara bağlama şeması](assets/baglanti-semasi.svg)
/// caption
Kablonun küçük ucu ESP32'nin altındaki micro-USB girişine, büyük ucu bilgisayara takılır.
///

<div class="pinoo-steps" markdown>

### Kabloyu tak

1. micro-USB kablonun **küçük ucunu**, ESP32'nin hemen altındaki girişe tak. Ucun bir yüzü düz, bir yüzü eğimlidir. Zorlamadan, kolayca giren yönü bul.
2. **Büyük ucunu** bilgisayarının USB girişine tak.

Kartın üzerinde küçük bir ışık yanacak. Bu, kartın elektrik aldığı anlamına gelir. :zap:

!!! warning "Doğru kablo önemli"

    Bazı kablolar yalnız şarj eder, veri taşımaz. Kartın ışığı yanıyor ama bir sonraki adımda bilgisayar kartı göremiyorsa **başka bir kablo dene**.

### Kartını seç

Arduino IDE'de **Araçlar > Kart > Pinoo ESP32 Boards > Pinoo ESP32** yolunu izle.

!!! danger "Yanlış kart seçme"

    Listede "ESP32 Dev Module" gibi başka ESP32 kartları da var. Onları değil, mutlaka **Pinoo ESP32**'yi seç. Yoksa kapı numaraları (DOOR1, DOOR2…) tanınmaz.

### Portu seç

**Port**, kartının bilgisayara bağlandığı kapıdır. Bilgisayar her USB cihazına bir ad verir.

**Araçlar > Port** (**Tools > Port**) menüsünü aç ve kartını seç:

| Bilgisayar | Port adı nasıl görünür? |
| --- | --- |
| :fontawesome-brands-windows: Windows | `COM3`, `COM5` gibi (numara değişebilir) |
| :fontawesome-brands-apple: macOS | `/dev/cu.usbserial-…` ya da `/dev/cu.SLAB_USBtoUART` |
| :fontawesome-brands-linux: Linux | `/dev/ttyUSB0` |

!!! tip "Hangisi benim kartım?"

    Listede birden çok port varsa kabloyu çıkar ve menüye tekrar bak. **Kaybolan port senin kartındır.** Kabloyu geri tak ve o portu seç.

</div>

Artık Arduino IDE'nin üst kısmında kartının adını ve portunu görmelisin:

![Arduino IDE'nin üst çubuğu](assets/ide-dugmeleri.svg)
/// caption
Arduino IDE'nin üst çubuğu: (1) Doğrula, (2) Yükle, (3) Kart ve port, (4) Seri Monitör
///

??? question "Port menüsü boş ya da soluk görünüyor"

    Bilgisayarın kartı göremiyor demektir. Sırayla dene:

    1. **Başka bir kablo** dene. En sık sebep budur.
    2. Kabloyu bilgisayarın **başka bir USB girişine** tak.
    3. **Sürücüyü kur.** Kartının USB çipine göre bu iki sürücüden biri gerekir. İkisini de kurmanın zararı yoktur:
        * [CP210x sürücüsü (Silicon Labs)](https://www.silabs.com/developer-tools/usb-to-uart-bridge-vcp-drivers){ target="_blank" }
        * [CH340 sürücüsü (WCH)](https://www.wch-ic.com/downloads/CH341SER_ZIP.html){ target="_blank" }

        Kurduktan sonra bilgisayarı yeniden başlat.

[:material-arrow-right-circle: Sıradaki adım: 4. İlk Kodunu Yükle](first-code.md){ .md-button .md-button--primary }

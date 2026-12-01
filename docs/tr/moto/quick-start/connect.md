---
icon: material/usb
---

# 3. Kartı Bilgisayara Bağla

Şimdi kartını kabloyla bilgisayara bağlayacağız ve Arduino IDE'ye "bu kartla çalışacağız" diyeceğiz.

<div class="pinoo-steps" markdown>

### Kabloyu tak

1. USB-C kablonun bir ucunu kartın sol alt köşesindeki **USB-C girişine** tak. USB-C'nin yönü yoktur, iki türlü de girer.
2. Diğer ucunu bilgisayarının USB girişine tak.

Kartın alt kenarındaki **POWER** ışığı yanacak. Bu, kartın elektrik aldığı anlamına gelir. :zap:

!!! warning "Doğru kablo önemli"

    Bazı kablolar yalnız şarj eder, veri taşımaz. Kartın ışığı yanıyor ama bir sonraki adımda bilgisayar kartı göremiyorsa **başka bir kablo dene**.

### Kartını seç

Arduino IDE'de **Araçlar > Kart > Pinoo AVR Boards > Pinoo Moto** yolunu izle.

!!! danger "Yanlış kart seçme"

    Listede "Arduino Uno" ya da "Pinoo ONE" gibi kartlar da var. Onları değil, mutlaka **Pinoo Moto**'yu seç. Yoksa motor çıkışları (`MOTOR1`…) ve kapı adları (`DOOR1`…) tanınmaz.

### Portu seç { #portu-sec }

**Port**, kartının bilgisayara bağlandığı kapıdır. Bilgisayar her USB cihazına bir ad verir.

**Araçlar > Port** (**Tools > Port**) menüsünü aç ve kartını seç:

| Bilgisayar | Port adı nasıl görünür? |
| --- | --- |
| :fontawesome-brands-windows: Windows | `COM3`, `COM5` gibi (numara değişebilir) |
| :fontawesome-brands-apple: macOS | `/dev/cu.usbserial-…` ya da `/dev/cu.wchusbserial…` |
| :fontawesome-brands-linux: Linux | `/dev/ttyUSB0` |

!!! tip "Hangisi benim kartım?"

    Listede birden çok port varsa kabloyu çıkar ve menüye tekrar bak. **Kaybolan port senin kartındır.** Kabloyu geri tak ve o portu seç.

</div>

??? question "Port menüsü boş ya da soluk görünüyor"

    Bilgisayarın kartı göremiyor demektir. Sırayla dene:

    1. **Başka bir kablo** dene. En sık sebep budur.
    2. Kabloyu bilgisayarın **başka bir USB girişine** tak.
    3. **Sürücüyü kur.** Pinoo Moto'nun USB çipi için CH340 sürücüsü gerekir: [CH340 sürücüsü (WCH)](https://www.wch-ic.com/downloads/CH341SER_ZIP.html){ target="_blank" }. Kurduktan sonra bilgisayarı yeniden başlat.

[:material-arrow-right-circle: Sıradaki adım: 4. İlk Kodun](first-code.md){ .md-button .md-button--primary }

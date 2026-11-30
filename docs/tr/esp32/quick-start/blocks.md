---
icon: material/puzzle
---

# 2. Bloklarla İlk Kod

Kod yazmanın en kolay yolu **bloklar**. Yapboz parçalarını birleştirir gibi blokları sürükleyip alt alta dizersin, kartın ne yapacağını söylemiş olursun. Tek bir harf yazmana gerek yok! Scratch kullandıysan bu bloklar sana çok tanıdık gelecek.

Bu adımda kartının iki ışığını **polis arabası** gibi yakıp söndüreceğiz. :police_car:

## Blokları nerede dizeceğiz?

İki seçeneğin var. İkisinde de aynı bloklarla çalışırsın:

<div class="grid cards" markdown>

-   :material-web:{ .lg } **pinoocode.com**

    Tarayıcıda açılır, **hiçbir şey kurmana gerek yok**. Chrome ya da Edge ile aç.

    [:octicons-arrow-right-24: pinoocode.com](https://pinoocode.com){ target="_blank" }

-   :material-monitor-arrow-down:{ .lg } **Pinoo Studio uygulaması**

    Bilgisayarına kurulan Pinoo Studio. İnternet olmadan da çalışır.

    [:octicons-arrow-right-24: Pinoo Studio'yu indir](https://pinoo.io/pages/pinoo-studio){ target="_blank" }

</div>

Bu sayfada **pinoocode.com** ile ilerleyeceğiz. Pinoo Studio uygulamasını kurduysan adımlar aynı.

## Editörü aç

<div class="pinoo-steps" markdown>

### Kartını seç

[pinoocode.com](https://pinoocode.com){ target="_blank" } adresine git. Kartların arasından **Pinoo ESP32**'ye tıkla.

### Dikey Bloklar'ı aç

Üstteki sekmelerden **Dikey Bloklar**'a, sonra sağdaki **Editörü Başlat** düğmesine tıkla.

![Pinoo ESP32 sayfasında Dikey Bloklar sekmesi ve Editörü Başlat düğmesi](assets/pinoocode-dikey-bloklar.png){ .ekran loading=lazy }

</div>

## İki mod var: Canlı Mod ve Yükleme Modu

Editörün üst çubuğunda **Canlı Mod** ve **Yükleme Modu** diye iki düğme var. İkisi farklı çalışır:

| | :material-cable-data: Canlı Mod | :material-upload: Yükleme Modu |
| --- | --- | --- |
| **Nasıl çalışır?** | Bloklar karta **anında** gider. Bir bloğa tıklarsın, kart hemen yapar. | Blokların hepsi **koda çevrilir** ve karta **yüklenir**. |
| **Bilgisayar gerekli mi?** | **Evet.** Kablo çıkarsa kart durur. | **Hayır.** Yükleme bitince kabloyu çıkarsan da kart çalışmaya devam eder (bir güç kaynağına bağlıysa). |
| **Neye yarar?** | Denemek, keşfetmek, ekrandaki karakterle (kukla) oyun yapmak. | Kendi başına çalışan projeler: robot, akıllı lamba, alarm... |
| **Hazırlık** | Karta bir kez **Kart Yazılımı** yüklenir (aşağıya bak). | Hazırlık gerekmez. |

Bu kılavuzda **Yükleme Modu** ile ilerleyeceğiz, çünkü yaptığın proje kartında kalıcı olur. Üst çubukta **Yükleme Modu**'na tıkla:

![Yükleme Modu'nda Pinoo Studio editörü](assets/pinoocode-yukleme-modu.png){ .ekran loading=lazy }

Editörde üç bölüm var:

* **Solda kategoriler:** Kontrol, Led ve Buzzer, Sensörler gibi renkli düğmeler. Birine tıklayınca o gruptaki bloklar görünür.
* **Ortada bloklar:** Kategoriye ait bloklar. Buradan sürükleyip sağa bırakırsın.
* **Sağda çalışma alanı:** Programını kurduğun boş alan.

??? info "Canlı Mod'u kullanmak istersen: Kart Yazılımı"

    Canlı Mod'da kart, bilgisayardan gelen komutları dinleyen özel bir yazılımla çalışır. Bu yazılımı karta bir kez yüklemen gerekir:

    1. Üst çubukta **Canlı Mod**'a tıkla.
    2. **Kart Yazılımını Yükle** düğmesine bas ve bitmesini bekle.

    Karta **başka bir kod** yüklersen (Yükleme Modu ya da Arduino IDE ile) bu yazılım silinir. Canlı Mod'a döndüğünde Kart Yazılımı'nı yeniden yüklemen gerekir.

## Kartını bağla

<div class="pinoo-steps" markdown>

### Kabloyu tak

Kartını micro-USB kablosuyla bilgisayara tak. Kartın üzerindeki küçük kırmızı ışık yanmalı.

### Karta Bağlan

Üst çubuktaki :material-link-variant: **Karta Bağlan** düğmesine tıkla. Açılan listeden kartının portunu seç (Windows'ta `COM3` gibi, macOS'ta `usbserial` ya da `SLAB` geçen bir ad) ve **Bağlan**'a bas.

</div>

!!! tip "Listede hiçbir şey yok mu?"

    Bilgisayarın kartı tanımıyor olabilir. Kartın USB sürücüsünü kurman gerekir. Nasıl yapılacağını [5. adımdaki "Port menüsü boş" bölümünde](connect.md#portu-sec) bulabilirsin. Bir de kablonun **veri taşıyabilen** bir kablo olduğundan emin ol.

## Blokları diz

Şimdi programımızı kuralım. Kartın iki ışığına **Sol** ve **Sağ** diyoruz. Biri kırmızı yanarken diğeri mavi yanacak, sonra yer değiştirecekler.

Programın bitince böyle görünecek:

<div class="blok-program">
<span class="blok blok-baslangic blok-satir">Pinoo Karta Yükle</span>
<span class="blok blok-kontrol">sürekli tekrarla</span>
<div class="blok-ic">
<span class="blok blok-led blok-satir"><span class="deger koyu">Sol</span> Dahili RGB LED Rengi Ayarla · Renk <span class="deger">🔴 kırmızı</span></span>
<span class="blok blok-led blok-satir"><span class="deger koyu">Sağ</span> Dahili RGB LED Rengi Ayarla · Renk <span class="deger">🔵 mavi</span></span>
<span class="blok blok-kontrol blok-satir"><span class="deger">0.5</span> saniye bekle</span>
<span class="blok blok-led blok-satir"><span class="deger koyu">Sol</span> Dahili RGB LED Rengi Ayarla · Renk <span class="deger">🔵 mavi</span></span>
<span class="blok blok-led blok-satir"><span class="deger koyu">Sağ</span> Dahili RGB LED Rengi Ayarla · Renk <span class="deger">🔴 kırmızı</span></span>
<span class="blok blok-kontrol blok-satir"><span class="deger">0.5</span> saniye bekle</span>
</div>
</div>

Adım adım kuralım:

<div class="pinoo-steps" markdown>

### Başlangıç bloğu

Soldan **Genel Bloklar**'a tıkla. **Pinoo Karta Yükle** bloğunu sürükleyip çalışma alanına bırak. Programın buradan başlar.

### Sürekli tekrarla

**Kontrol**'e tıkla. **sürekli tekrarla** bloğunu sürükle ve **Pinoo Karta Yükle**'nin altına yapıştır. Bloklar birbirine yaklaşınca "tık" diye birleşir.

### Işık blokları

**Led ve Buzzer**'a tıkla. **Dahili RGB LED Rengi Ayarla** bloğunu **sürekli tekrarla**'nın ağzının içine bırak. İçindeki listeden **Sol**'u, renk kutusundan **kırmızı**yı seç.

Aynı bloktan bir tane daha ekle. Bu sefer **Sağ** ve **mavi** seç.

### Bekleme

**Kontrol**'den **saniye bekle** bloğunu ekle ve içine `0.5` yaz.

### Yer değiştir

Son üç bloğu bir kez daha ekle, ama renkleri ters seç: **Sol mavi**, **Sağ kırmızı**. Sonuna yine **0.5 saniye bekle** ekle.

</div>

!!! info "Bir bloğu kopyalamanın kısa yolu"

    Bir bloğa sağ tıklayıp **Çoğalt**'ı seçersen aynısından bir tane daha elde edersin. Sonra yalnız rengini değiştirirsin.

## Karta yükle

Üst çubuktaki :material-upload: **Kodu Yükle** düğmesine bas. Alttaki **Terminal**'de yüklemenin ilerlediğini görürsün. İlk yükleme biraz uzun sürebilir, bekle.

## Ne olmalı?

Kartının iki ışığı **kırmızı-mavi, mavi-kırmızı** diye yanıp sönmeli. Tıpkı bir polis arabası gibi! :police_car: :red_circle: :blue_circle:

Şimdi kabloyu çıkarıp kartı bir güç kaynağına (örneğin powerbank) bağlarsan ışıklar yine yanar. Yükleme Modu'nun gücü bu: program artık kartının içinde.

Tebrikler, ilk blok programını yaptın! :partying_face:

## Deneyerek öğren

??? example "Deney 1: Başka renkler"

    Renk kutularından yeşil, sarı ya da mor seç. Kodu yeniden yükle ve sonucu gör.

??? example "Deney 2: Daha hızlı, daha yavaş"

    **saniye bekle** bloklarındaki `0.5` sayısını değiştir. `0.1` çok hızlı yanıp söndürür, `2` her rengi 2 saniye tutar.

??? example "Deney 3: Kodun gizli yüzü"

    Editörün üstündeki **C++** sekmesine tıkla. Blokların aslında bu yazıya dönüştüğünü göreceksin! Bu, Arduino IDE ile yazacağın kodun aynısı. Bloklardan sonra yazarak kodlamaya geçmek istersen [4. adımdan](install.md) devam edebilirsin.

## Bir sorun mu çıktı?

??? question "Kodu Yükle'ye bastım ama yükleme başlamadı"

    Önce **Karta Bağlan** ile kartı bağladığından emin ol. Bağlantı koptuysa kabloyu çıkarıp takıp yeniden bağlan.

??? question "Yükleme yarıda kaldı ya da hata verdi"

    Kart kod alma moduna geçememiş olabilir. **Kodu Yükle**'ye tekrar bas, yükleme başlar başlamaz kartın üzerindeki **BOOT** düğmesine basılı tut, ilerleme başlayınca bırak.

??? question "Yükleme bitti ama ışık yanmıyor"

    Kartın **EN** düğmesine bir kez bas. Kart yeniden başlar ve program çalışır. Bir de **Pinoo Karta Yükle** bloğunun en üstte olduğundan ve diğer blokların ona bağlı olduğundan emin ol. Ayrı duran bloklar karta gitmez.

[:material-arrow-right-circle: Sıradaki adım: 3. Bloklarla İlk Modül](blocks-module.md){ .md-button .md-button--primary }

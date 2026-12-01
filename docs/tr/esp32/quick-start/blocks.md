---
icon: material/puzzle
---

# 2. Bloklarla İlk Kod

Kod yazmanın en kolay yolu **bloklar**. Yapboz parçalarını birleştirir gibi blokları sürükleyip alt alta dizersin, kartın ne yapacağını söylemiş olursun. Tek bir harf yazmana gerek yok! Scratch kullandıysan bu bloklar sana çok tanıdık gelecek.

Bu adımda kartının iki ışığını **polis arabası** gibi yakıp söndüreceğiz. :police_car:

<figure class="pinoo-video-dosya" markdown="0">
  <video controls preload="metadata" poster="../assets/video/studio-ilk-kod.jpg">
    <source src="../assets/video/studio-ilk-kod.mp4" type="video/mp4">
  </video>
  <figcaption>Bu adımın videosu</figcaption>
</figure>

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

Bu sayfadaki adımları **Pinoo Studio** uygulamasıyla denedik. pinoocode.com'da da bloklar ve adımlar aynıdır.

## Editörü aç

<div class="pinoo-steps" markdown>

### Kartını seç

Pinoo Studio'yu aç (ya da [pinoocode.com](https://pinoocode.com){ target="_blank" } adresine git). Kartların arasından **Pinoo ESP32**'ye tıkla.

### Dikey Bloklar'ı aç

Üstteki sekmelerden **Dikey Bloklar**'a, sonra sağdaki **Editörü Başlat** düğmesine tıkla.

![Pinoo ESP32 sayfasında Dikey Bloklar sekmesi ve Editörü Başlat düğmesi](assets/studio-dikey-bloklar.png){ .ekran loading=lazy }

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

![Yükleme Modu'nda Pinoo Studio editörü](assets/studio-editor-program.png){ .ekran loading=lazy }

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

Üst çubuktaki :material-link-variant: **Karta Bağlan** düğmesine tıkla. Açılan pencerede kartın **Cihaz adı** altında görünür (Windows'ta `COM20` gibi bir ad). Yanındaki **Bağlan** düğmesine bas.

"Bağlandı" yazısını görünce **Editöre Git**'e bas ve editöre dön.

</div>

!!! tip "Listede hiçbir şey yok mu?"

    Önce pencerenin altındaki **Yenile** düğmesine bas. Hâlâ boşsa bilgisayarın kartı tanımıyor olabilir: kartın USB sürücüsünü (CP210x) kurman gerekir. Pinoo Studio'nun **Dikey Bloklar** sayfasında sürücüyü indirme bağlantısı var. Ayrıntılar [5. adımdaki "Port menüsü boş" bölümünde](connect.md#portu-sec). Bir de kablonun **veri taşıyabilen** bir kablo olduğundan emin ol.

## Blokları diz

Şimdi programımızı kuralım. Kartın iki ışığına **Sol** ve **Sağ** diyoruz. Biri kırmızı yanarken diğeri mavi yanacak, sonra yer değiştirecekler.

Programın bitince böyle görünecek:

![Pinoo Studio'da polis ışığı programı](assets/studio-polis-isigi-program.png){ .ekran loading=lazy }

!!! warning "Renk vermek yetmez, ışığı yakmak gerekir"

    **Dahili RGB LED Rengi Ayarla** bloğu ışığın rengini yalnız **hazırlar**. Işığın o renkte yanması için arkasından **RGB LED yak** bloğunu eklemelisin. Bu bloğu unutursan yükleme başarılı olur ama ışıklar hiç yanmaz.

Adım adım kuralım:

<div class="pinoo-steps" markdown>

### Başlangıç bloğu

Soldan **Genel Bloklar**'a tıkla. **Pinoo Karta Yükle** bloğunu sürükleyip çalışma alanına bırak. Programın buradan başlar.

### Sürekli tekrarla

**Kontrol**'e tıkla. **sürekli tekrarla** bloğunu sürükle ve **Pinoo Karta Yükle**'nin altına yapıştır. Bloklar birbirine yaklaşınca kendiliğinden birleşir.

### Renk blokları

**Led ve Buzzer**'a tıkla. **Dahili RGB LED Rengi Ayarla** bloğunu **sürekli tekrarla**'nın ağzının içine bırak. Listede **Sol** seçili, renk de **kırmızı** gelir; böyle kalsın.

Aynı bloktan bir tane daha ekle ve birincinin altına yapıştır. Bu sefer listeden **Sağ**'ı seç. Rengi maviye çevirmek için renk kutusuna tıkla ve en üstteki **Renk** kaydırıcısını sağa, yaklaşık **65**'e kadar çek.

### Işıkları yak

**Led ve Buzzer**'dan **RGB LED yak** bloğunu iki renk bloğunun altına ekle. Hazırladığın renkleri ışıklara gönderen blok bu.

### Bekleme

**Kontrol**'den **saniye bekle** bloğunu ekle ve içindeki `1`'i `0.5` yap.

### Yer değiştir

İlk renk bloğuna sağ tıkla ve **Kopyasını çıkart**'ı seç. Altındaki bütün bloklar da kopyalanır. Kopyayı bekleme bloğunun altına yapıştır. Kopyadaki renkleri ters çevir: **Sol mavi**, **Sağ kırmızı**.

</div>

!!! info "Renk kaydırıcısı"

    **Renk** kaydırıcısı 0'dan 100'e kadar gider: **0 kırmızı**, yaklaşık **17 sarı**, **33 yeşil**, **65 mavi**, **80 mor**. **Parlaklık** kaydırıcısını sola çekersen ışık söner gibi kararır.

## Karta yükle

Üst çubuktaki :material-upload: **Kodu Yükle** düğmesine bas. **Yüklüyor...** yazan bir pencere açılır. Pinoo Studio önce bloklarını koda çevirir, sonra karta gönderir. Bu 1-2 dakika sürebilir.

**Yükleme Başarılı** yazısını görünce **Tamam**'a bas. İstersen alttaki **Terminal**'i açıp yüklemenin ayrıntılarını görebilirsin.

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

    Editörün üstündeki **C++** sekmesine tıkla. Blokların aslında bu yazıya dönüştüğünü göreceksin! **RGB LED yak** bloğunun koddaki karşılığı `show()` satırıdır. Bloklardan sonra yazarak kodlamaya geçmek istersen [4. adımdan](install.md) devam edebilirsin.

## Bir sorun mu çıktı?

??? question "Kodu Yükle'ye bastım ama yükleme başlamadı"

    Önce **Karta Bağlan** ile kartı bağladığından emin ol. Bağlantı koptuysa kabloyu çıkarıp takıp yeniden bağlan.

??? question "Yükleme yarıda kaldı ya da hata verdi"

    Kart kod alma moduna geçememiş olabilir. **Kodu Yükle**'ye tekrar bas, yükleme başlar başlamaz kartın üzerindeki **BOOT** düğmesine basılı tut, ilerleme başlayınca bırak.

??? question "Yükleme Başarılı dedi ama ışık yanmıyor"

    En sık sebep: **RGB LED yak** bloğu eksik. Renk blokları ışığı yalnız hazırlar, yakmaz. Her renk çiftinin altında **RGB LED yak** olduğundan emin ol.

    Bir de **Pinoo Karta Yükle** bloğunun en üstte olduğuna ve diğer blokların ona bağlı olduğuna bak. Ayrı duran bloklar karta gitmez. Hâlâ yanmıyorsa kartın **EN** düğmesine bir kez bas.

[:material-arrow-right-circle: Sıradaki adım: 3. Bloklarla İlk Modül](blocks-module.md){ .md-button .md-button--primary }

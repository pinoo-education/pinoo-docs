---
icon: material/toy-brick-plus-outline
---

# 3. Bloklarla İlk Modül

Kartının kendi ışıklarını bloklarla yaktın. Şimdi karta **modül takacağız**: bir LED ve bir buton. Butona bastığında LED yanacak, bıraktığında sönecek.

## Modül nasıl takılır?

Her modülün bir kablosu var. Kablonun iki ucu da telefon kablosu ucuna benzer.

1. Kablonun bir ucunu **modüle**, diğer ucunu **kartın kapısına** tak.
2. Ucun üzerindeki küçük tırnak tek yönde girer. **"Klik"** sesini duyana kadar it.
3. Çıkarırken tırnağa bastır ve öyle çek. Kablodan zorla çekme.

!!! warning "Modülleri takarken kartın kablosunu çıkar"

    Modül takıp çıkarmadan önce kartın USB kablosunu çıkarmak en güvenlisidir. İşin bitince kabloyu geri tak.

## Bağlantı

<div class="grid" markdown>

<div markdown>

**Gerekenler**

* LED modülü
* Buton modülü
* 2 modül kablosu

**Bağlantı**

* LED modülünü **Kapı 1**'e tak.
* Buton modülünü **Kapı 2**'ye tak.

</div>

```mermaid
flowchart LR
  B["Buton modülü"] -- kablo --> K2["Kapı 2"]
  K1["Kapı 1"] -- kablo --> L["LED modülü"]
  subgraph P["Pinoo ESP32"]
    K1
    K2
  end
```

</div>

## Programın fikri

Kart sürekli şu soruyu soracak: **"Butona basılıyor mu?"**

* **Evet** ise: LED'i yak.
* **Hayır** ise: LED'i söndür.

Bunu bir **eğer... ise... değilse** bloğuyla yaparız. Günlük hayatta da böyle düşünürüz: *Eğer yağmur yağıyorsa şemsiye al, değilse alma.*

Programın bitince böyle görünecek:

<div class="blok-program">
<span class="blok blok-baslangic blok-satir">Pinoo Karta Yükle</span>
<span class="blok blok-kontrol">sürekli tekrarla</span>
<div class="blok-ic">
<span class="blok blok-kontrol">eğer <span class="blok blok-operator"><span class="blok blok-sensor">Buton Kapı <span class="deger">2</span> Değeri Oku</span> = <span class="deger">1</span></span> ise</span>
<div class="blok-ic">
<span class="blok blok-led blok-satir">LED Kapı <span class="deger">1</span> Değeri <span class="deger">1</span> Ayarla</span>
</div>
<span class="blok blok-kontrol blok-satir">değilse</span>
<div class="blok-ic">
<span class="blok blok-led blok-satir">LED Kapı <span class="deger">1</span> Değeri <span class="deger">0</span> Ayarla</span>
</div>
</div>
</div>

!!! info "1 ve 0 ne demek?"

    Kartlar "açık" ve "kapalı" yerine **1** ve **0** der. Butona basılıysa buton **1** söyler, basılı değilse **0**. LED'e **1** verirsen yanar, **0** verirsen söner.

## Blokları diz

Editörde **Yükleme Modu** seçili olsun. Önceki programı silmek için çalışma alanındaki blokları sol taraftaki blok listesine sürükleyip bırakabilirsin.

<div class="pinoo-steps" markdown>

### Başlangıç ve tekrar

**Genel Bloklar**'dan **Pinoo Karta Yükle**'yi, altına da **Kontrol**'den **sürekli tekrarla**'yı yerleştir.

### Eğer... değilse

**Kontrol**'den **eğer ... ise ... değilse** bloğunu **sürekli tekrarla**'nın içine bırak.

### Soru: butona basılıyor mu?

**Operatörler**'den yeşil **=** bloğunu, **eğer**'in yanındaki altıgen boşluğa bırak.

**Sensörler**'den **Buton Kapı Değeri Oku** bloğunu **=**'in sol kutusuna bırak, kapı numarasını **2** yap. **=**'in sağ kutusuna `1` yaz.

### LED'i yak

**Led ve Buzzer**'dan **LED Kapı Değeri Ayarla** bloğunu **eğer**'in ilk ağzına bırak. Kapıyı **1**, değeri **1** yap.

### LED'i söndür

Aynı bloktan birini de **değilse**'nin ağzına bırak. Kapıyı **1**, değeri **0** yap.

### Yükle

Kartın bağlı olduğundan emin ol ve **Kodu Yükle**'ye bas.

</div>

## Ne olmalı?

Butona bastığında LED **yanmalı**, bıraktığında **sönmeli**. :bulb:

Tebrikler! Artık kartın etrafındaki dünyayı **algılayan** (buton) ve ona **tepki veren** (LED) bir program yaptın. Bütün robotlar ve akıllı cihazlar bu şekilde çalışır.

## Kendini dene

??? example "Görev 1: Ters çevir"

    Programı öyle değiştir ki LED normalde yansın, butona basınca sönsün.

    ??? tip "İpucu"

        **eğer** ve **değilse** içindeki değerleri yer değiştir: `1` yerine `0`, `0` yerine `1`.

??? example "Görev 2: Kapı numarasıyla oyna"

    LED modülünü **Kapı 3**'e tak. Programda neyi değiştirmen gerekir?

    ??? tip "İpucu"

        **LED Kapı** bloklarındaki kapı numarasını `3` yap.

??? example "Görev 3: Buzzer ekle"

    Elinde buzzer modülü varsa **Kapı 4**'e tak. **Led ve Buzzer**'dan **Buzzer Kapı Değeri Ayarla** bloğunu kullanarak butona basınca LED'le birlikte buzzer'ın da ötmesini sağla.

## Sırada ne var?

<div class="grid cards" markdown>

-   :material-keyboard-outline:{ .lg } **Yazarak kodlama**

    ***

    Bloklarla rahatladıysan bir sonraki seviyeye geç: Arduino IDE ile kodunu yazarak yönet.

    [:octicons-arrow-right-24: 4. Arduino IDE'yi Kur](install.md)

-   :material-toy-brick-outline:{ .lg } **Diğer modüller**

    ***

    Işık, ses, mesafe, sıcaklık... Her modülün nasıl kullanıldığını öğren.

    [:octicons-arrow-right-24: Modüllerin kullanımı](../modules/led.md)

-   :material-map-outline:{ .lg } **Kapılar**

    ***

    Hangi modül hangi kapıya takılır, kapıların renkleri ne anlatır?

    [:octicons-arrow-right-24: Pinoo ESP32 Kart Şeması](../basics/board-map.md)

</div>

---
icon: material/puzzle
---

# 4. Pinoo Studio ile İlk Kod

Kod yazmanın en kolay yolu **bloklar**. Yapboz parçalarını birleştirir gibi blokları sürükleyip dizersin. Bu adımda **butona basınca yanan bir LED** yapacağız.

## Modülleri tak

!!! warning "Modülleri takarken gücü kapat"
    Modül takıp çıkarmadan önce kartın gücünü kapatmak en güvenlisidir.

* **Buton modülünü Kapı 3**'e tak.
* **LED modülünü Kapı 4**'e tak.

```mermaid
flowchart LR
  B["Buton<br/>Kapı 3"] -- "basıldı mı?" --> E["Pinoo Pi<br/>karar verir"]
  E -- "yak / söndür" --> L["LED<br/>Kapı 4"]
```

## Programın fikri

Kart sürekli şu soruyu soracak: **"Butona basılıyor mu?"**

* **Evet** ise: LED'i yak.
* **Hayır** ise: LED'i söndür.

Bunu bir **eğer... ise... değilse** bloğuyla yaparız.

## Blokları diz

<div class="pinoo-steps" markdown>

### Pinoo Studio'yu aç

Pinoo OS masaüstünden ya da Pinoo Welcome ekranından **Pinoo Studio**'yu aç. Kart ekranında **Pinoo Pi Hat** kartını seç, **Dikey Bloklar** sekmesine geç ve **Editörü Başlat**'a tıkla. Editör karta Raspberry Pi üzerinden kendiliğinden bağlanır; port seçmen, USB kablosu takman ya da sürücü kurman gerekmez.

![Pinoo Studio, Pinoo Pi Hat kartı: Dikey Bloklar sekmesi ve Editörü Başlat düğmesi](../assets/pi-studio-dikey-bloklar.png){ width="560" loading=lazy }

### Başlangıç bloğu

**Olaylar** grubundan **🏴 tıklandığında** bloğunu çalışma alanına sürükle. Program yeşil bayrağa tıklayınca bu bloktan başlar.

### Sürekli tekrarla

**sürekli tekrarla** bloğunu **tıklandığında** bloğunun altına yapıştır. İçine bir **eğer ... ise ... değilse** bloğu yerleştir. Blokları bulmak için soldaki arama kutusunu kullanabilirsin.

### Soru: butona basılıyor mu?

**eğer**'in yanındaki boşluğa bir **=** bloğu koy. Sol kutusuna **Buton Kapı [3] Değeri Oku** bloğunu koy ve kapıyı **3** yap. Sağ kutuya `1` yaz.

### LED'i yak ve söndür

**eğer**'in içine **LED Kapı [4] Değeri [1] Ayarla** bloğunu koy: kapı **4**, değer **1** olsun. **değilse**'nin içine aynı bloktan bir tane daha koy, değerini **0** yap.

![Pinoo Studio'da biten program: yeşil bayrak, sürekli tekrarla, eğer buton 1 ise LED 1, değilse LED 0](../assets/pi-studio-program.png){ width="700" loading=lazy }

### Yükle

Kodu karta yükle. Pinoo Studio blokları koda çevirip Pinoo Pi'ye gönderir.

</div>

!!! info "1 ve 0 ne demek?"
    Kartlar "açık" ve "kapalı" yerine **1** ve **0** der. Butona basılıysa buton **1** söyler. LED'e **1** verirsen yanar, **0** verirsen söner.

## Ne olmalı?

Butona bastığında LED **yanmalı**, bıraktığında **sönmeli**. :bulb:

Pinoo Studio'da **kod** görünümüne geçersen blokların aslında yazılı bir koda dönüştüğünü görürsün. Bir sonraki adımda aynı işi bu şekilde, yazarak yapacağız.

Tebrikler, Pinoo Pi ile ilk blok programını yaptın! :partying_face:

[:material-arrow-right-circle: Sıradaki adım: 5. Arduino IDE ile İlk Kod](first-code-arduino.md){ .md-button .md-button--primary }

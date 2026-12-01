---
icon: material/download
---

# 2. Pinoo OS'u Kur

Raspberry Pi'nin çalışması için bir işletim sistemine ihtiyacı var. Biz **Pinoo OS**'u kullanacağız: Pinoo Studio, Arduino IDE ve Pinoo araçları içinde hazır gelir.

Bu adımı **başka bir bilgisayarda** yapacaksın. Pinoo OS'u microSD karta yazacak, sonra kartı Raspberry Pi'ye takacaksın. Bunu **yalnız bir kez** yaparsın.

<div class="pinoo-steps" markdown>

### Raspberry Pi Imager'ı indir ve kur

[raspberrypi.com/software](https://www.raspberrypi.com/software/){ target="_blank" } adresinden **Raspberry Pi Imager**'ı indir ve bilgisayarına kur. Bu program işletim sistemini microSD karta yazar.

### Pinoo OS'u indir

[Pinoo OS İmajını İndir](https://dev.proteales.com.tr/pinoo/2026-05-06-pinooos-2026-arm64.zip){ target="_blank" } bağlantısından dosyayı indir ve kolay bulacağın bir yere kaydet.

### microSD kartı bilgisayara tak

Kartı, kart okuyucuyla bilgisayarına bağla.

### Imager'da Pinoo OS'u seç

Raspberry Pi Imager'ı aç ve şu sırayı izle:

1. **Cihaz** bölümünden **Raspberry Pi 5**'i seç.
2. **İS seçimi** bölümünden **Özel İmaj Kullan**'ı seç ve indirdiğin Pinoo OS dosyasını göster.
3. **İleri**'ye tıkla.

### Yaz

Listeden **doğru microSD kartı** seç ve **YAZ**'a tıkla. Yazma birkaç dakika sürer.

!!! warning "Dikkat"
    Bu işlem kartın içindeki her şeyi siler. Doğru kartı seçtiğinden emin ol.

</div>

Yazma bitince microSD kartı bilgisayardan çıkar.

Daha ayrıntılı anlatım için [Pinoo OS Nasıl Kurulur?](../basics/install-pinoo-os.md) ve [Raspberry Pi Imager Nedir?](../basics/raspberry-pi-imager.md) sayfalarına bakabilirsin.

[:material-arrow-right-circle: Sıradaki adım: 3. Kartı Tak ve Aç](first-start.md){ .md-button .md-button--primary }

# Pinoo OS Nasıl Kurulur?

### Pinoo OS kurulumu

Bu sayfada Pinoo OS'u microSD karta yazıp Raspberry Pi'ye kuracaksın.

İlk kez yapıyorsan sorun değil. Adımları sırayla uygula.

### Başlamadan önce hazırla

* Raspberry Pi 5
* microSD kart
* Kart okuyucu
* Bilgisayar
* Raspberry Pi Imager

!!! info "Bilgi"

    En az `16 GB` microSD kart kullanman önerilir.

### Bu sayfadaki terimler

* **İmaj dosyası** — Kuruluma hazır işletim sistemi dosyasıdır.
* **microSD kart** — İşletim sisteminin kurulacağı hafıza kartıdır.
* **Yazdırma** — Sistemi hafıza kartına kurulum için aktarma işlemidir.

<div class="pinoo-steps" markdown>

### Raspberry Pi Imager'ı indir

<a href="https://www.raspberrypi.com/software/" class="button primary" data-icon="download">Raspberry Pi Imager İndir</a>

Programı bilgisayarına kur. Bu programı birazdan kartı hazırlamak için kullanacaksın.

### Pinoo OS dosyasını indir

<a href="https://dev.proteales.com.tr/pinoo/2026-05-06-pinooos-2026-arm64.zip" class="button primary" data-icon="download">Pinoo OS İmajını İndir</a>

Dosyayı bilgisayarında kolay bulacağın bir yere kaydet.

### microSD kartı bilgisayara tak

Kartı okuyucu ile bilgisayara bağla. Kurulum bu kartın içine yapılacak.

### İmaj dosyasını seç

Raspberry Pi Imager'ı aç.

Sonra şu sırayı izle:

1. **Cihaz** bölümünden **Raspberry Pi 5** seç.
2. **İS seçimi** bölümünden **Özel İmaj Kullan** seçeneğini aç.
3. İndirdiğin Pinoo OS dosyasını seç.
4. **İleri** butonuna tıkla.

### microSD kartı seç ve yazdır

Listeden doğru microSD kartı seç. Ardından **YAZ** butonuna tıkla.

!!! warning "Dikkat"

    Bu işlem kartın içindeki tüm verileri siler. Doğru kartı seçtiğinden emin ol.

### Kartı Raspberry Pi'ye tak

Yazdırma bitince kartı çıkar. Sonra şu adımları uygula:

1. microSD kartı Raspberry Pi'ye tak.
2. Pinoo Pi kartını GPIO pinlerine yerleştir.
3. Güç bağlantısını yap.
4. Cihaz açılınca ilk ayarları tamamla.

</div>

### Kurulum bittiğinde ne olur?

Pinoo OS açılır. Pinoo ile uyumlu araçlar kullanıma hazır olur.

Sonrasında IoT aktivasyonunu yaparak Pinoo OS'u kullanmaya başlayabilirsin.

* [pinoo-os-ile-iot-aktivasyonu-nasil-yapilir.md](../pinoo-pi-ve-iot-iliskisi/pinoo-os-ile-iot-aktivasyonu-nasil-yapilir.md "mention")

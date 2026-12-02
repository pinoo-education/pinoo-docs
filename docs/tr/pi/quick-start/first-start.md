---
icon: material/power
---

# 3. Kartı Tak ve Aç

Şimdi her şeyi birleştirip Raspberry Pi'yi ilk kez açacağız.

!!! warning "Takarken güç kapalı olsun"
    Pinoo Pi'yi takıp çıkarırken Raspberry Pi'nin ve Pinoo Pi'nin gücü **kapalı** olmalı.

<div class="pinoo-steps" markdown>

### microSD kartı tak

Pinoo OS'u yazdığın microSD kartı Raspberry Pi'nin altındaki kart yuvasına tak.

### Pinoo Pi'yi Raspberry Pi'ye tak

Pinoo Pi'nin altındaki uzun soketi Raspberry Pi'nin **GPIO pinlerine** hizala ve yavaşça, eşit bastırarak tak. Pinler bükülmemeli; bütün pinler soketin içine girmeli.

### Ekranı, klavyeyi ve fareyi bağla

Ekranı Raspberry Pi'nin HDMI girişine, klavyeyi ve fareyi USB girişlerine tak.

### Gücü bağla

**9V–12V DC** adaptörü Pinoo Pi'nin **DC güç girişine** tak. Ayrıntılar için [DC Girişi](../onboard/dc-input.md) sayfasına bak.

Bu adaptör **Raspberry Pi 5'i de besler**; Raspberry Pi'ye ayrıca USB-C güç kablosu takmana gerek yok.

### İlk açılış

Raspberry Pi açılır ve Pinoo OS yüklenir. İlk açılışta **Pinoo OS Kurulum Aracı** gelir. Adımları aşağıda sırayla göreceksin.

</div>

## Pinoo OS Kurulum Aracı

İlk açılışta gelen kurulum aracı kartını kullanıma hazırlar. Ekrandaki sırayı izle. Ekran görüntülerinde Türkçe arayüz görünür.

<div class="pinoo-steps" markdown>

### Dilini seç

**Türkçe**, **English** ya da **Français** düğmesine tıkla.

![Dil seçimi ekranı: Türkçe, English, Français](../assets/pi-kurulum-01-dil-secimi.png){ width="420" loading=lazy }

### Başla'ya tıkla

Araç hangi adımları yapacağını gösterir: bölge ve dil, kullanıcı hesabı, internet bağlantısı, cihaz aktivasyonu ve yazılım güncellemeleri. İnternet ve aktivasyon yalnız **Pinoo IoT Platformu** içindir. İnternet yoksa kurulumu yine de bitirebilirsin.

![Pinoo OS Kurulum Aracı karşılama ekranı](../assets/pi-kurulum-02-kurulum-araci.png){ width="420" loading=lazy }

### Kullanıcı hesabını oluştur

Bir kullanıcı adı ve şifre yaz. Şifreyi aynı şekilde iki kez gir ve bir yere not et. Sonra **İleri**'ye tıkla.

![Kullanıcı hesabı oluşturma ekranı](../assets/pi-kurulum-03-kullanici-hesabi.png){ width="420" loading=lazy }

### İnternete bağlan

Kablolu bağlantın yoksa **Wi-Fi ile bağlan**'a tıkla. İnternetin yoksa **İnternetsiz Devam Et**'i seçebilirsin.

![İnternet bağlantısı ekranı](../assets/pi-kurulum-04-internet-baglantisi.png){ width="420" loading=lazy }

Listeden Wi-Fi ağını seç ve **Bağlan**'a tıkla.

![Wi-Fi ağı seçme ekranı](../assets/pi-kurulum-05-wifi-agi-sec.png){ width="420" loading=lazy }

Ağın şifresini yaz ve yine **Bağlan**'a tıkla.

![Wi-Fi şifresi ekranı](../assets/pi-kurulum-06-wifi-sifresi.png){ width="420" loading=lazy }

### Güncellemeleri kontrol et

**Güncellemeleri Kontrol Et**'e tıklarsan sistem güncellenir. Bu işlem biraz zaman alabilir. İstemezsen **Atla**'ya tıkla.

![Yazılım güncellemeleri ekranı](../assets/pi-kurulum-07-yazilim-guncellemeleri.png){ width="420" loading=lazy }

</div>

## Pinoo Welcome

Pinoo OS açılınca **Pinoo Welcome** karşılama ekranı gelir. Buradan Pinoo Studio, Arduino IDE ve diğer araçlara hızlıca ulaşabilirsin. Ayrıntılar: [Pinoo Welcome Nedir?](../basics/pinoo-welcome.md)

![Pinoo Welcome Giriş ekranı](../assets/pi-welcome-giris.png){ width="560" loading=lazy }

**Giriş** sekmesinde **Aktivasyon** ve **İnternet** durumunu görürsün.

## Pinoo Pi Hat paneli

Masaüstünün sağ tarafında **Pinoo Pi Hat** paneli görünür. Kartın 8 kapısını ve her kapıda ne olduğunu gösterir. Boş kapıda **boş** yazar. Renkler kapının türünü anlatır: **analog**, **dijital** ve **ultrasonik / I2C**. Panelin altındaki **Pinoo Studio** düğmesiyle blok editörünü açabilirsin.

![Pinoo Pi Hat durum paneli](../assets/pi-hat-durum-paneli.png){ width="240" loading=lazy }

!!! tip "IoT aktivasyonu"
    İlk kurulumda e-posta adresinle **IoT aktivasyonu** yapabilirsin. Böylece Pinoo Pi'nin verilerini iot.pinoo.io'da görürsün. Adımlar: [Pinoo OS ile IoT Aktivasyonu](../iot/iot-activation.md)

[:material-arrow-right-circle: Sıradaki adım: 4. Pinoo Studio ile İlk Kod](first-code-studio.md){ .md-button .md-button--primary }

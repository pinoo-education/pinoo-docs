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

Raspberry Pi açılır ve Pinoo OS yüklenir. İlk açılışta senden birkaç ayar istenir (dil, saat, Wi-Fi). Ekrandaki adımları izle.

</div>

## Pinoo Welcome

Pinoo OS açılınca **Pinoo Welcome** karşılama ekranı gelir. Buradan Pinoo Studio, Arduino IDE ve diğer araçlara hızlıca ulaşabilirsin. Ayrıntılar: [Pinoo Welcome Nedir?](../basics/pinoo-welcome.md)

!!! tip "IoT aktivasyonu"
    İlk kurulumda e-posta adresinle **IoT aktivasyonu** yapabilirsin. Böylece Pinoo Pi'nin verilerini iot.pinoo.io'da görürsün. Adımlar: [Pinoo OS ile IoT Aktivasyonu](../iot/iot-activation.md)

[:material-arrow-right-circle: Sıradaki adım: 4. Pinoo Studio ile İlk Kod](first-code-studio.md){ .md-button .md-button--primary }

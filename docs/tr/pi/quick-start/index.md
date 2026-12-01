---
icon: material/rocket-launch
---

# Pinoo Pi ile Hızlı Başlangıç

Merhaba! :wave: Bu kılavuzda Pinoo Pi'yi kutusundan çıkarıp Raspberry Pi'ye takacak, **Pinoo OS**'u kuracak ve **ilk kodunu** hem bloklarla (Pinoo Studio) hem de yazarak (Arduino IDE) çalıştıracaksın. Her adımı birlikte, yavaş yavaş yapacağız.

!!! info "Pinoo Pi nasıl çalışır?"
    Pinoo Pi, bir **Raspberry Pi**'nin üzerine takılan bir karttır. Raspberry Pi küçük bir bilgisayardır: ekran, klavye ve fare bağlayıp normal bir bilgisayar gibi kullanırsın. Pinoo Studio ve Arduino IDE bu bilgisayarın içinde, **Pinoo OS** üzerinde hazır gelir. Yani ayrı bir bilgisayara ihtiyacın yok.

## Neye ihtiyacın var?

<div class="grid cards" markdown>

-   :material-developer-board:{ .lg } **Pinoo Pi kartı**

    Üzerinde 8 renkli kapı olan kart.

-   :material-raspberry-pi:{ .lg } **Raspberry Pi 5**

    Pinoo Pi'nin altına takılan küçük bilgisayar.

-   :material-sd:{ .lg } **microSD kart ve kart okuyucu**

    En az **16 GB**. Pinoo OS buna kurulacak.

-   :material-monitor:{ .lg } **Ekran, klavye ve fare**

    Raspberry Pi'yi bilgisayar gibi kullanmak için.

-   :material-power-plug:{ .lg } **Güç adaptörü**

    Pinoo Pi için **9V–12V DC** adaptör.

-   :material-laptop:{ .lg } **Başka bir bilgisayar** *(yalnız 2. adım için)*

    Pinoo OS'u microSD karta yazmak için.

</div>

## Yol haritası

| Adım | Ne yapacaksın? | Süre |
| --- | --- | --- |
| [1. Kartını Tanı](meet-the-board.md) | Kartın üzerindeki parçaları ve renkli kapıları öğreneceksin. | 5 dk |
| [2. Pinoo OS'u Kur](install-os.md) | Pinoo OS'u microSD karta yazacaksın. | 20 dk |
| [3. Kartı Tak ve Aç](first-start.md) | Pinoo Pi'yi Raspberry Pi'ye takıp ilk kez açacaksın. | 10 dk |
| [4. Pinoo Studio ile İlk Kod](first-code-studio.md) | Bloklarla, butona basınca yanan bir LED yapacaksın. | 15 dk |
| [5. Arduino IDE ile İlk Kod](first-code-arduino.md) | Aynı işi yazarak yapacaksın. | 15 dk |

## Küçük sözlük

| Kelime | Ne demek? |
| --- | --- |
| **Pinoo OS** | Raspberry Pi'de çalışan, Pinoo araçlarının hazır geldiği işletim sistemi. |
| **HAT** | Raspberry Pi'nin üzerine takılan ek kart. Pinoo Pi bir HAT'tir. |
| **Kod** | Karta ne yapacağını söyleyen yazı ya da bloklar. |
| **Modül** | Karta takılan küçük parça: LED, buton, sensör gibi. |
| **Kapı** | Kartın kenarlarındaki renkli, numaralı prizler. Modüller kabloyla bunlara takılır. |

[:material-arrow-right-circle: Hadi başlayalım: 1. Kartını Tanı](meet-the-board.md){ .md-button .md-button--primary }

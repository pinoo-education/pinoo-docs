---
icon: material/developer-board
---

# 1. Kartını Tanı

Önce kartına yakından bakalım ve aşağıdaki şemayla karşılaştıralım.

![Pinoo Pi kart şeması](../assets/pinoo-pi-sema.png)
/// caption
Pinoo Pi (Raspberry Pi HAT) kart şeması
///

## Kartın üzerinde neler var?

| | Parça | Ne işe yarar? |
| --- | --- | --- |
| :material-chip: | **RP2040 mikrodenetleyici** | Kartın kendi beyni. Modülleri, motorları ve ışıkları o çalıştırır. |
| :material-numeric-1-box-multiple: | **8 renkli kapı** | Kartın kenarlarındaki numaralı prizler. Modülleri kabloyla buralara takarsın. |
| :material-power-plug: | **DC güç girişi** | Kartın yan tarafındaki yuvarlak giriş. **9V–12V** adaptör buraya takılır. |
| :material-engine: | **Motor ve step motor girişleri** | Ortadaki beyaz soketler. DC motor ya da step motor bağlarsın. |
| :material-palette: | **RGB LED** | Kartın üzerindeki renkli ışık. |
| :material-volume-high: | **Buzzer** | Kartın üzerindeki siyah yuvarlak parça. Ses çıkarır. |
| :material-raspberry-pi: | **GPIO soketi** | Alttaki uzun soket. Pinoo Pi buradan Raspberry Pi'ye takılır. |

## Renkli kapılar ne anlatır?

| Kapı | Renk | Anlamı | Örnek modüller |
| --- | --- | --- | --- |
| **1 ve 2** | <span class="pinoo-renk" style="background:#e02020"></span> **Kırmızı** ve <span class="pinoo-renk" style="background:#f4d000"></span> **sarı** | **Analog**, iki pinli: değer yavaş yavaş değişir | Işık sensörü, potansiyometre, toprak nemi, joystick |
| **3 ve 8** | <span class="pinoo-renk" style="background:#8a1538"></span> **Mor** ve <span class="pinoo-renk" style="background:#2e9e3e"></span> **yeşil** | **Dijital**, iki pinli | Ultrasonik mesafe sensörü, LCD ekran (Kapı 8) |
| **4, 5, 6 ve 7** | <span class="pinoo-renk" style="background:#8a1538"></span> **Mor** | **Dijital**: açık ya da kapalı | LED, buton, buzzer, hareket sensörü |

Modüllerin üzerinde de aynı renkli etiketler var. **Modülün etiketindeki renklerin hepsi kapıda da varsa**, o modül o kapıya takılır.

!!! example "Kolay hatırla"

    **Mor = aç/kapa işleri** (ışık yak, düğmeye bas). **Kırmızı = ölçme işleri** (ne kadar aydınlık, ne kadar nemli).

Ayrıntılar için [Pinoo Pi Kart Şeması](../modules/board-map.md) sayfasına bakabilirsin.

[:material-arrow-right-circle: Sıradaki adım: 2. Pinoo OS'u Kur](install-os.md){ .md-button .md-button--primary }

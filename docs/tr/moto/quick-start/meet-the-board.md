---
icon: material/developer-board
---

# 1. Kartını Tanı

Önce kartına yakından bakalım. Kartını masaya, **yazılar okunacak şekilde** koy. Aşağıdaki resimle karşılaştır.

![Pinoo Moto kartı](../assets/pinoo-moto-etiketli-1.png){ width="460" }
/// caption
Pinoo Moto kartı (V1.1)
///

## Kartın üzerinde neler var?

| | Parça | Ne işe yarar? |
| --- | --- | --- |
| :material-chip: | **Mikrodenetleyici (siyah kare çip)** | Kartın beyni. Yazdığın kodu çalıştırır. Arduino Uno'daki çipin aynısıdır (ATmega328P). |
| :material-usb-port: | **USB-C girişi** | Sol alt köşedeki giriş. Kartı bilgisayara **bu girişten** bağlayacaksın. Kod buradan yüklenir, kart elektriğini de buradan alır. |
| :material-numeric-1-box-multiple: | **4 renkli kapı** | Alt kenardaki numaralı prizler. Modülleri kabloyla buralara takarsın. |
| :material-engine: | **4 motor sürücüsü ve beyaz soketler** | Üst kenardaki dört blok. Her biri iki DC motoru ya da bir step motoru sürer. Motorlar beyaz soketlere takılır. |
| :material-power-plug: | **VM1 / VM2 güç girişi** | Sol taraftaki yeşil vidalı giriş. Motorların gücü buradan gelir (pil ya da adaptör). |
| :material-axis-arrow: | **Servo pinleri** | Ortadaki sarı-kırmızı-siyah pin sırası. 16 servoya kadar takabilirsin. |
| :material-palette: | **2 renkli ışık (RGB1, RGB2)** | Sağ kenardaki iki küçük ışık. İstediğin renkte yanabilirler. İlk kodunda bunları yakacağız. |
| :material-volume-high: | **Buzzer** | İki ışığın arasındaki siyah kare. Ses çıkarır. |
| :material-bluetooth: | **Bluetooth modülü** | Ortadaki mavi modül. Telefonla konuşmak için. |

## Renkli kapılar ne anlatır?

Her kapının üzerinde bir **numara** ve **renkler** var. Renkler o kapıya hangi modülün takılabileceğini söyler:

| Kapı | Renk | Anlamı | Örnek modüller |
| --- | --- | --- | --- |
| **1 ve 2** | <span class="pinoo-renk" style="background:#8a1538"></span> **Mor** ve <span class="pinoo-renk" style="background:#2e9e3e"></span> **yeşil** | **Dijital**: açık ya da kapalı | LED, buton, buzzer, hareket sensörü, ultrasonik mesafe sensörü |
| **3** | <span class="pinoo-renk" style="background:#e02020"></span> **Kırmızı** ve <span class="pinoo-renk" style="background:#f4d000"></span> **sarı** | **Analog**: değer yavaş yavaş değişir | Işık sensörü, potansiyometre, toprak nemi, joystick |
| **4** | <span class="pinoo-renk" style="background:#e02020"></span> **Kırmızı** ve <span class="pinoo-renk" style="background:#ffffff;border:1px solid #999"></span> **beyaz** | **I2C**: ekran gibi akıllı modüller | LCD ekran |

Modüllerin üzerinde de aynı renkli etiketler var. **Modülün etiketindeki renklerin hepsi kapıda da varsa**, o modül o kapıya takılır.

!!! example "Kolay hatırla"

    **Mor = aç/kapa işleri** (ışık yak, düğmeye bas). **Kırmızı = ölçme işleri** (ne kadar aydınlık, ne kadar nemli).

Kapıların tam listesi için [Pinoo Moto Kart Şeması](../basics/board-map.md) sayfasına bakabilirsin. Şimdilik bilmen gereken bu kadar!

[:material-arrow-right-circle: Sıradaki adım: 2. Arduino IDE'yi Kur](install.md){ .md-button .md-button--primary }

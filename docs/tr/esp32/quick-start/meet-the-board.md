---
icon: material/developer-board
---

# 1. Kartını Tanı

Önce kartına yakından bakalım. Kartını masaya, **yazılar okunacak şekilde** koy. Aşağıdaki resimle karşılaştır.

![Pinoo ESP32 kartı](../assets/pinoo-esp32-v1-2.png){ width="460" }
/// caption
Pinoo ESP32 kartı (Shield V1.2)
///

## Kartın üzerinde neler var?

| | Parça | Ne işe yarar? |
| --- | --- | --- |
| :material-chip: | **ESP32 (ortadaki altın kare)** | Kartın beyni. Yazdığın kodu çalıştırır. İçinde Wi-Fi ve Bluetooth da var, yani internete bağlanabilir. |
| :material-usb-port: | **micro-USB girişi** | ESP32'nin altındaki küçük giriş. Kartı bilgisayara **bu girişten** bağlayacaksın. Kod buradan yüklenir, kart elektriğini de buradan alır. |
| :material-numeric-1-box-multiple: | **10 renkli kapı** | Kartın iki kenarındaki numaralı prizler. Modülleri kabloyla buralara takarsın. |
| :material-palette: | **2 renkli ışık (RGB LED)** | Kartın üst kısmında, "RGB" yazan iki küçük ışık. İstediğin renkte yanabilirler. İlk kodunda bunları yakacağız. |
| :material-led-on: | **Kullanıcı LED'i** | Üst köşede "USER LED" yazan küçük ışık. |
| :material-remote: | **Kızılötesi alıcı (IR)** | Kumandadan gelen sinyalleri okur. Tıpkı televizyondaki gibi. |
| :material-engine: | **Motor çıkışları** | Üstteki beyaz soketler. Motor takıp araba yapabilirsin. |
| :material-gesture-tap-button: | **BOOT ve EN düğmeleri** | ESP32'nin altındaki iki küçük düğme. EN kartı yeniden başlatır. BOOT'u yalnız kod yüklenmezse kullanacağız. |

## Renkli kapılar ne anlatır?

Her kapının üzerinde bir **numara** ve **renkler** var. Renkler o kapıya hangi modülün takılabileceğini söyler:

| Renk | Anlamı | Örnek modüller |
| --- | --- | --- |
| <span class="pinoo-renk" style="background:#8a1538"></span> **Mor** | **Dijital**: açık ya da kapalı, iki durumu var | LED, buton, buzzer, hareket sensörü |
| <span class="pinoo-renk" style="background:#8a1538"></span> **Mor** ve <span class="pinoo-renk" style="background:#2e9e3e"></span> **yeşil** | **İki sinyalli dijital** | Ultrasonik mesafe sensörü |
| <span class="pinoo-renk" style="background:#e02020"></span> **Kırmızı** | **Analog**: değer yavaş yavaş değişir | Işık sensörü, potansiyometre, toprak nemi |
| <span class="pinoo-renk" style="background:#e02020"></span> **Kırmızı** ve <span class="pinoo-renk" style="background:#f4d000"></span> **sarı** | **İki analog**: iki değeri birden okur | Joystick, çizgi izleme |
| <span class="pinoo-renk" style="background:#e02020"></span> **Kırmızı** ve <span class="pinoo-renk" style="background:#ffffff;border:1px solid #999"></span> **beyaz** | **I2C**: ekran gibi akıllı modüller | LCD ekran (Kapı 10) |

Modüllerin üzerinde de aynı renkli etiketler var. **Modülün etiketindeki renklerin hepsi kapıda da varsa**, o modül o kapıya takılır. Örneğin joystick'in etiketi kırmızı-sarıdır, bu yüzden kırmızı ve sarı rengi olan Kapı 6, 7 ya da 8'e takılır.

!!! example "Kolay hatırla"

    **Mor = aç/kapa işleri** (ışık yak, düğmeye bas). **Kırmızı = ölçme işleri** (ne kadar aydınlık, ne kadar nemli).

!!! warning "Kapı 5 ve Kapı 9'a dikkat"

    Bu iki kapı **yalnız okur**. Buton ya da sensör takabilirsin ama **LED, buzzer gibi çalışması için elektrik gönderilmesi gereken modüller burada çalışmaz**. Işık yakmak istiyorsan başka bir kapı seç.

Kapıların tam listesi için [Pinoo ESP32 Kart Şeması](../basics/board-map.md) sayfasına bakabilirsin. Şimdilik bilmen gereken bu kadar!

[:material-arrow-right-circle: Sıradaki adım: 2. Bloklarla İlk Kod](blocks.md){ .md-button .md-button--primary }

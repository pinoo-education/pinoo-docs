---
icon: material/map-outline
---

# Pinoo ESP32 Kart Şeması

Bu sayfa, Pinoo ESP32 kartında hangi bağlantının nerede olduğunu ve hangi pine bağlı olduğunu tek bakışta gösterir. Bir modülü takmadan ya da kod yazmadan önce buraya göz atman yanlış kapıya takma hatalarını önler.

***

## 1. Kartın Üzerinde Neler Var?

![Pinoo ESP32 kartı (Shield V1.2)](../assets/pinoo-esp32-v1-2.png){ width="563" loading=lazy }

* **ESP32-WROOM-32D:** Wi-Fi ve Bluetooth'u kendi içinde barındıran mikrodenetleyici. İnternete bağlanmak için ek modül gerekmez.
* **10 adet RJ11 kapısı:** Sensör ve modülleri kablo karmaşası olmadan tak-çalıştır bağlamak içindir.
* **Motor sürücüsü (L293D):** 2 DC motor ya da 1 step motor sürer.
* **Dahili bileşenler:** Kullanıcı LED'i, 2 adet RGB LED ve kızılötesi (IR) alıcı.
* **USB girişi:** Kartı enerjilendirmek ve kod yüklemek içindir.
* **BOOT ve EN düğmeleri:** Kod yükleme sırasında ve kartı yeniden başlatmak için kullanılır.

***

## 2. Kapı ve Pin Haritası

Kodda her kapıyı `DOOR1` … `DOOR10` adlarıyla kullanırsın. Pin numaralarını yazman gerekmez, Pinoo SDK senin yerine halleder.

| Kapı | Renk | pin4 | pin2 | Besleme | Tür |
| --- | --- | --- | --- | --- | --- |
| **Kapı 1** (`DOOR1`) | Mor | D16 | – | 5V | Dijital + PWM, tek sinyal |
| **Kapı 2** (`DOOR2`) | Mor | D17 | – | 5V | Dijital + PWM, tek sinyal |
| **Kapı 3** (`DOOR3`) | Mor / Yeşil | D18 | D19 | 5V | Dijital + PWM, çift sinyal |
| **Kapı 4** (`DOOR4`) | Mor / Yeşil | D5 | D23 | 5V | Dijital + PWM, çift sinyal |
| **Kapı 5** (`DOOR5`) | Mor / Kırmızı | D36 | D39 | 5V | **Yalnız giriş**, iki analog |
| **Kapı 6** (`DOOR6`) | Kırmızı, Mor, Yeşil, Sarı | D27 | D14 | 3,3V | Dijital + analog, çift sinyal |
| **Kapı 7** (`DOOR7`) | Kırmızı, Mor, Yeşil, Sarı | D25 | D26 | 5V | Dijital + analog, çift sinyal |
| **Kapı 8** (`DOOR8`) | Kırmızı, Mor, Yeşil, Sarı | D32 | D33 | 3,3V | Dijital + analog, çift sinyal |
| **Kapı 9** (`DOOR9`) | Kırmızı / Mor | D34 | D35 | 5V | **Yalnız giriş**, iki analog |
| **Kapı 10** (`DOOR10`) | Kırmızı / Beyaz | D21 (SDA) | D22 (SCL) | 5V | I2C |

!!! info "Bilgi"

    **Renkler ne anlatır?** Mor ve yeşil dijital sinyali, kırmızı ve sarı analog sinyali, kırmızı ve beyaz I2C hattını gösterir. Dört renkli kapılar (6, 7, 8) hem dijital hem analog kullanılabilir. Bu, Pinoo Moto'daki renk diliyle aynıdır.

!!! info "Bilgi"

    **Dijital, analog, I2C ne demek?**

    * **Dijital:** Açık ya da kapalı gibi iki durumlu sinyal. LED, buton, hareket sensörü gibi modüller kullanır.
    * **Analog:** Değer yavaş yavaş değişir. Işık seviyesi, toprak nemi gibi ölçümlerde kullanılır. Pinoo SDK, ESP32'nin analog okumasını diğer Pinoo kartlarıyla aynı aralığa (0–1023) çevirir.
    * **I2C:** Birden fazla cihazın aynı iki kablo üzerinden konuşabildiği haberleşme yöntemi. LCD ekran bunu kullanır.

!!! warning "Dikkat"

    * **Kapı 5 ve Kapı 9 yalnızca okur.** Bu kapıların pinleri (D34, D35, D36, D39) çıkış veremez. LED, buzzer gibi çıkış modülleri buraya takılmaz. Buton, eğim ve hareket sensörü gibi giriş modülleri ile ışık, potansiyometre gibi analog modüller için uygundur.
    * **Wi-Fi açıkken Kapı 6 ve Kapı 7'den analog okuma yapılamaz.** Bu kapılar ESP32'nin ikinci analog dönüştürücüsüne (ADC2) bağlıdır ve Wi-Fi bu dönüştürücüyü kullanır. İnternete bağlı (IoT) projelerde analog sensörleri **Kapı 5, 8 ya da 9**'a tak.
    * **Kapı 6 ve Kapı 8 modüle 3,3V verir**, diğer kapılar 5V verir.

***

## 3. Hangi Modül Hangi Kapıya Takılır?

| Modül türü | Örnekler | Takılabileceği kapılar |
| --- | --- | --- |
| Dijital çıkış | LED, Buzzer, RGB LED, Sıcaklık-Nem | 1, 2, 3, 4, 6, 7, 8 |
| Dijital giriş | Buton, Hareket (PIR), Eğim ve Darbe | 1, 2, 3, 4, 5, 6, 7, 8, 9 |
| Çift sinyal dijital | Ultrasonik mesafe | 3, 4, 6, 7, 8 |
| Analog | Işık (LDR), Potansiyometre, Toprak nem, Su seviye | 5, 6, 7, 8, 9 (Wi-Fi açıkken 5, 8, 9) |
| İki analog | Joystick, Çizgi izleme | 6, 7, 8 (Wi-Fi açıkken 8) |
| I2C | LCD ekran | 10 |

Bir modülü yanlış türde bir kapıya tanımlarsan kod derlenirken Pinoo SDK sana hata verir.

***

## 4. Dahili Bileşenler

| Bileşen | Pin | Kodda kullanımı |
| --- | --- | --- |
| Kullanıcı LED | D13 | `PINOO_INTERNAL_LED` |
| RGB LED (2 adet, NeoPixel) | D13 | `PINOO_INTERNAL_RGB` (0. LED RGB1, 1. LED RGB2) |
| Kızılötesi (IR) alıcı | D12 | `PINOO_INTERNAL_IR` |

!!! warning "Kullanıcı LED'i ve RGB LED'ler aynı pini paylaşır"
    Kullanıcı LED'i ile iki RGB LED (kartta RGB D13.1 ve D13.2 yazar) aynı D13 pinine bağlıdır. Aynı programda `Pinoo_Led(PINOO_INTERNAL_LED)` ile `Pinoo_RgbLed` kullanma: LED'i açıp kapatmak RGB LED'lere giden veriyi bozar. RGB LED'leri kullanıyorsan yalnız `Pinoo_RgbLed` kullan.

Pinoo ESP32'de **dahili buzzer, dahili buton ve dahili ışık sensörü yoktur.** Ses için kapıya Buzzer modülü takabilirsin.

***

## 5. Motor Çıkışları

Kartın üzerindeki L293D motor sürücüsü iki DC motor ya da bir step motor sürebilir.

| Çıkış | Pinler | Kodda kullanımı |
| --- | --- | --- |
| Motor 1 | D0, D2 | `Pinoo_DcMotor` |
| Motor 2 | D4, D15 | `Pinoo_DcMotor` |
| Step motor | D0, D2, D15, D4 (iki motor çıkışının tamamı, bobin sırası kart etiketindeki gibi) | `Pinoo_Stepper` |

Step motor iki DC motor çıkışını birlikte kullandığı için ikisi aynı anda çalıştırılamaz.

***

## 6. Doğru Kartı Seçtiğinden Emin Ol

Arduino IDE'de kodu yüklemeden önce **Araçlar > Kart > Pinoo ESP32 Boards > Pinoo ESP32** seçili olmalıdır. Kurulum için [4. Arduino IDE'yi Kur](../quick-start/install.md) sayfasına bak.

***

## Sonraki Adım

* [Pinoo ESP32 Kartı Nedir?](what-is-pinoo-esp32.md)
* [Modüllerin Kullanımı](../modules/led.md)


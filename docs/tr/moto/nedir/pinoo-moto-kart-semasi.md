# Pinoo Moto Kart Şeması

Bu sayfa, Pinoo Moto kartında hangi bağlantının nerede olduğunu ve hangi pine bağlı olduğunu tek bakışta gösterir. Bir modülü takmadan ya da kod yazmadan önce buraya göz atman yanlış kapıya takma hatalarını önler.

***

## 1. Kartın Üzerinde Neler Var?

![Etiketli Pinoo Moto kartı](../assets/pinoo-moto-etiketli-1.png){ width="563" loading=lazy }

* **4 adet RJ11 kapısı:** Sensör ve modülleri kablo karmaşası olmadan tak-çalıştır bağlamak içindir.
* **Motor çıkışları:** 8 DC motor, 4 step motor ya da 16'ya kadar servo kanalı. Ayrıntılar için [Motor Kanal Haritası](../../moto/motorlarin-kullanimi/motor-kanal-haritasi.md) sayfasına bak.
* **Motor güç girişleri (VM1 / VM2):** Motorları kartın mantık devresinden bağımsız beslemek içindir.
* **Dahili bileşenler:** Kullanıcı LED'i, pasif buzzer, 2 adet RGB LED ve Bluetooth çipi.
* **Soketler:** Harici Wi-Fi için ESP-01 soketi.
* **Type-C girişi:** Kartı enerjilendirmek ve kod yüklemek içindir.

***

## 2. Kapı ve Pin Haritası

![Pinoo Moto kapı ve pin haritası](../assets/moto-kapi-ve-pin-haritasi-1.svg)

Kodda her kapıyı `DOOR1`, `DOOR2`, `DOOR3` ve `DOOR4` adlarıyla kullanırsın. Pin numaralarını hiç yazman gerekmez, Pinoo SDK senin yerine halleder.

| Kapı                 | Renk            | pin4     | pin2     | Tür                        |
| -------------------- | --------------- | -------- | -------- | -------------------------- |
| **Kapı 1** (`DOOR1`) | Mor / Yeşil     | D12      | D13      | Dijital, çift sinyal       |
| **Kapı 2** (`DOOR2`) | Mor / Yeşil     | D10      | D11      | Dijital + PWM, çift sinyal |
| **Kapı 3** (`DOOR3`) | Kırmızı / Sarı  | A6       | A7       | Yalnız analog giriş        |
| **Kapı 4** (`DOOR4`) | Kırmızı / Beyaz | A4 (SDA) | A5 (SCL) | I2C + analog giriş         |

!!! info "Bilgi"

    **Dijital, analog, I2C ne demek?**

    * **Dijital:** Açık ya da kapalı gibi iki durumlu sinyal. LED, buton, hareket sensörü gibi modüller kullanır.
    * **Analog:** Değer yavaş yavaş değişir. Işık seviyesi, toprak nemi gibi ölçümlerde kullanılır.
    * **I2C:** Birden fazla cihazın aynı iki kablo üzerinden konuşabildiği haberleşme yöntemi. LCD ekran bunu kullanır.

!!! warning "Dikkat"

    * **Kapı 3** yalnızca analog okur. A6 ve A7 pinleri dijital çıkış veremez, bu yüzden LED, buton gibi dijital modüller buraya takılmaz.
    * **Kapı 4** I2C hattıdır. Motor sürücüsü (PCA9685) de aynı hattı kullanır. Dijital modüller (LED, buton, hareket sensörü vb.) Kapı 4'e takılamaz.
    * **Kapı 1'in pin2'si (D13)** kartın üzerindeki kullanıcı LED'i ile aynı pindir. Ultrasonik gibi pin2'yi kullanan bir modül Kapı 1'e takılırsa kartın üzerindeki LED hızlı hızlı yanıp söner, bu normaldir.

***

## 3. Hangi Modül Hangi Kapıya Takılır?

![Modül ve kapı uyumluluk tablosu](../assets/moto-modul-kapi-uyumu-1.svg)

Bir modülü yanlış türde bir kapıya tanımlarsan kod derlenirken Pinoo SDK sana hata verir. Hata mesajlarının ne anlama geldiğini [Sorun Giderme](../../moto/sorun-giderme.md) sayfasında bulabilirsin.

***

## 4. Dahili Bileşenler

| Bileşen                    | Pin     | Kodda kullanımı         |
| -------------------------- | ------- | ----------------------- |
| Kullanıcı LED              | D13     | `PINOO_INTERNAL_LED`    |
| Pasif buzzer               | D8      | `PINOO_INTERNAL_BUZZER` |
| RGB LED (2 adet, NeoPixel) | D9      | `PINOO_INTERNAL_RGB`    |
| Bluetooth (JDY-23)         | D0 / D1 | `Pinoo_Bluetooth`       |
| ESP-01 soketi              | D0 / D1 | ,                       |

!!! warning "Dikkat"

    Bluetooth, ESP-01 soketi ve USB aynı seri hattı (D0 / D1) paylaşır. ESP-01 takılıyken karta kod yüklenemez, yüklemeden önce ESP-01'i çıkar.

Pinoo Moto'da **dahili IR alıcı, dahili buton ve dahili ışık sensörü yoktur.**

***

## 5. Serbest Pinler (Jumper)

Kartın kenarında doğrudan kullanabileceğin serbest pinler de vardır:

* Analog: `A0`, `A1`, `A2`, `A3`
* Dijital: `D2`, `D3`, `D4`, `D5`, `D6`, `D7`

***

## 6. Doğru Kartı Seçtiğinden Emin Ol

Arduino IDE'de kodu yüklemeden önce **Araçlar > Kart > Pinoo AVR Boards > Pinoo Moto** seçili olmalıdır. Genel bir "Arduino Uno" seçersen kod `Pinoo.h: No such file or directory` hatasıyla derlenmez. **Pinoo ONE** seçersen kod derlenir ama SDK kartı Pinoo ONE sanar ve motor kanalları çalışmaz. Kurulum için [Pinoo Boards Kütüphanesi](pinoo-boards-kutuphanesi-nedir-nasil-kurulur-ve-kullanilir.md) sayfasına bak.

***

## Sonraki Adım

* [Motor Kanal Haritası](../../moto/motorlarin-kullanimi/motor-kanal-haritasi.md)
* [Modüllerin Kullanımı](../modullerin-kullanimi/led-modulu-nedir-nasil-kullanilir.md)

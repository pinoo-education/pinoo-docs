# Sorun Giderme

Pinoo Moto ile çalışırken karşılaşabileceğin en yaygın sorunları ve çözümlerini bu sayfada bulabilirsin. Sorunu bulmak için aşağıdaki başlıklara göz at.

***

## 1. Kart Bilgisayarda Görünmüyor (Port Seçilemiyor)

**Belirti:** Arduino IDE'de **Araçlar > Port** menüsünde kartın portu çıkmıyor.

1. **Kabloyu kontrol et:** Kullandığın Type-C kablo yalnızca şarj kablosu olabilir. **Veri aktarabilen** bir kablo kullan.
2. **Aygıt Yöneticisi'ne bak:** Windows'ta **Bağlantı Noktaları (COM ve LPT)** altında kartın görünüp görünmediğini kontrol et. Sarı ünlem varsa ya da hiç görünmüyorsa **CH340 sürücüsünü** kur: [CH340 sürücüsünü indir](https://www.wch-ic.com/downloads/ch341ser_zip.html)
3. **Farklı bir USB portu dene.**

***

## 2. Kod Yüklenmiyor

**Belirti:** Yükleme sırasında `avrdude: stk500_recv(): programmer is not responding` gibi bir hata çıkıyor.

* **ESP-01 takılıysa çıkar.** ESP-01 soketi, Bluetooth ve USB aynı seri hattı (D0 / D1) paylaşır. Kodu yükleyip bittikten sonra ESP-01'i yerine takabilirsin.
* **Doğru kartı seçtiğinden emin ol:** **Araçlar > Kart > Pinoo AVR Boards > Pinoo Moto**.
* **Doğru portu seçtiğinden emin ol:** **Araçlar > Port**.

Dahili Bluetooth (JDY-23) varken kod yüklemek sorun çıkarmaz, Pinoo Moto'da bu test edildi.

***

## 3. Kart Seçeneklerinde "Pinoo" Çıkmıyor

**Belirti:** **Kart Yöneticisi**'nde `Pinoo` aratınca sonuç gelmiyor.

* **Kart Yöneticisi URL'lerini** tam kopyaladığından emin ol. Adımlar için [Pinoo Boards Kütüphanesi](nedir/pinoo-boards-kutuphanesi-nedir-nasil-kurulur-ve-kullanilir.md) sayfasına bak.
* İnternet bağlantını kontrol et.
* Arduino IDE'yi kapatıp yeniden aç.

***

## 4. Derleme Hataları (E01, E02, ...)

Bir modülü uygun olmayan bir kapıya tanımlarsan Pinoo SDK, kodu derlerken `PINOO ERROR [E..]` ile başlayan bir hata verir. Bu hata, kartının zarar görmesini önlemek için vardır.

!!! info "Bilgi"

    Pinoo SDK'nın en güncel sürümünde (1.0.4 ve üzeri) hata mesajları Pinoo Moto kapılarıyla (Kapı 1 – Kapı 4) yazılır. Daha eski sürümlerde "Port 7, Port 8, Port 9, Port 10" gibi numaralar geçebilir. Bunlar Pinoo ONE kartına aittir. **Pinoo Moto'da kapılar yalnızca Kapı 1 – Kapı 4'tür.** Pinoo AVR Boards paketini Kart Yöneticisi'nden güncelle.

| Hata    | Ne demek?                                                                                                   | Pinoo Moto'da çözüm                                                                       |
| ------- | ----------------------------------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------- |
| **E01** | Analog modül (ışık, potansiyometre, toprak nem, su seviye) analog olmayan kapıya tanımlandı                 | `DOOR3` ya da `DOOR4` kullan                                                              |
| **E02** | Modül çift sinyalli dijital bir kapı istiyor (ultrasonik mesafe). Kapı 3 ve Kapı 4'e takılamaz              | `DOOR1` ya da `DOOR2` kullan                                                              |
| **E03** | LCD ekran I2C kapısına bağlanmalı                                                                           | `DOOR4` kullan                                                                            |
| **E04** | Joystick ya da Çizgi İzleme sensörü iki analog girişli bir kapı istiyor                                     | `DOOR3` kullan (`DOOR4` de kabul edilir, motor sürücüyle ortak I2C olduğu için önerilmez) |
| **E13** | Dijital modül (LED, buton, hareket vb.) dijital olmayan kapıya tanımlandı                                   | `DOOR1` ya da `DOOR2` kullan                                                              |
| **E14** | Servo bir kapıya tanımlandı (`Pinoo_Servo(DOOR1)`). Pinoo Moto'da servo motor sürücüsünün kanalına bağlanır | `Pinoo_Servo(8)` gibi 0 – 15 arası kanal numarası yaz                                     |

### Örnek

```cpp
// HATA: Işık sensörü (LDR) analog modüldir, Kapı 1 dijitaldir.
Pinoo_Ldr ldr(DOOR1);   // E01

// DOĞRU: Işık sensörünü Kapı 3'e tak.
Pinoo_Ldr ldr(DOOR3);
```

Hangi modül hangi kapıya takılır, [Kart Şeması](../moto/nedir/pinoo-moto-kart-semasi.md) sayfasındaki tabloda görebilirsin.

***

## 5. Kod Derlenmiyor: `Pinoo.h: No such file or directory`

**Belirti:** Derleme `Pinoo.h: No such file or directory` hatasıyla duruyor.

* Arduino IDE'de kart olarak **Arduino Uno** (ya da başka bir Arduino kartı) seçili. Pinoo kütüphanesi yalnızca Pinoo kartları seçiliyken görünür. **Araçlar > Kart > Pinoo AVR Boards > Pinoo Moto** seç.
* **Pinoo ONE** seçiliyse kod derlenir ama kartın motor kanalları çalışmaz. Kartı **Pinoo Moto** olarak değiştir.

***

## 6. Modül Çalışmıyor ya da Değer Gelmiyor

| Belirti                                                         | Olası neden                                                                  | Çözüm                                                                                                             |
| --------------------------------------------------------------- | ---------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------------------------- |
| Hiçbir şey olmuyor                                              | Modül yanlış kapıya takılı ya da kodda başka bir kapı yazılı                 | Kabloyu ve koddaki `DOOR1`, `DOOR2`... ifadesini karşılaştır                                                      |
| Sensör değeri hep sabit                                         | `begin()` çağrılmamış                                                        | Her modül için `setup()` içinde `begin()` yaz                                                                     |
| LCD ekran boş                                                   | LCD Kapı 4'e takılı değil, `backlight()` çağrılmamış ya da I2C adresi farklı | `DOOR4` kullan, `lcd.backlight()` yaz, ekranın adresi `0x27` değilse `Pinoo_Lcd lcd(DOOR4, adres)` ile adresi yaz |
| Seri monitörde anlamsız karakterler var                         | Baud hızı uyuşmıyor                                                          | Seri monitörün hızını koddaki `Serial.begin(...)` değeriyle aynı yap                                              |
| Ultrasonik takılıyken kartın üzerindeki LED hızlı yanıp sönüyor | Kapı 1'in pin2'si (D13) dahili LED ile aynı pin                              | Normal, ultrasonik TRIG sinyali bu pine gider                                                                     |

***

## 7. Motorlar Çalışmıyor

* **Motor gücünü kontrol et:** Motorlar VM1 / VM2 güç girişlerinden beslenir. USB yalnızca kartı çalıştırır.
* **Kanal çakışmasını kontrol et:** Aynı sürücü bloğunu iki farklı türde kullanma. Ayrıntılar için [Motor Kanal Haritası](../moto/motorlarin-kullanimi/motor-kanal-haritasi.md) sayfasına bak.
* **Doğru kartı seç:** Arduino IDE'de **Pinoo Moto** seçili değilse motor kanalları beklenen gibi çalışmaz.
* **Yönü kontrol et:** Motor ters dönüyorsa kablolarını ters çevir ya da hız değerinin işaretini değiştir.

***

## 8. Bluetooth ile Veri Gelmiyor

* Bluetooth modülü, bilgisayarla konuşmak için kullanılan aynı seri hattı (D0 / D1) paylaşır. Seri monitörü açık tutarken Bluetooth'tan gelen veriler karışabilir.
* `bluetooth.begin(9600)` ifadesinin kodda olduğundan emin ol.
* Telefondan Pinoo Kontrol Merkezi ile bağlanıyorsan kart türünü **Moto** seç. Cihaz **JDY-23** adıyla görünür, şifre yoktur.

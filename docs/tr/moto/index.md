---
icon: material/hand-wave
---

# Hoş Geldin

Pinoo Moto Docs'a hoş geldin. Buradan Pinoo Moto kartı için hazırlanmış projelere, bilgilere ve kullanım rehberlerine erişebilirsin.

<div class="pinoo-steps" markdown>

### Arduino IDE Kurulumu

Pinoo Moto kartını metin tabanlı kodlayabilmek için bilgisayarımıza Arduino IDE yazılımını kurman gerekir.

1. [Arduino Resmi Web Sitesi'ni](https://www.arduino.cc/en/software) ziyaret edin.
2. İşletim sisteminize (Windows, macOS, Linux) uygun olan en güncel kararlı sürümü indirin.
3. İndirdiğiniz kurulum dosyasını çalıştırarak ekrandaki yönergeleri takip edin ve kurulumu tamamlayın.

* [Arduino IDE Nedir? Nasıl Kullanılır?](basics/arduino-ide.md)

### Pinoo Boards Kütüphanesini Yükleme

Arduino IDE'nin Pinoo kart ailesini tanıması için kart kütüphanesini (board manager) eklemeliyiz.

1. Arduino IDE uygulamasını açın. Dosya (File) > Tercihler (Preferences) menüsüne girin.
2. Ek Devre Kartları Yöneticisi URL'leri (Additional Boards Manager URLs) kısmına Pinoo kart paketinin URL adresini yapıştırın ve 'Tamam' deyin.
3. Araçlar (Tools) > Kart (Board) > Kart Yöneticisi... (Boards Manager...) adımlarını takip edin.
4. Arama çubuğuna `Pinoo` yazın ve çıkan kart paketini Kur (Install) butonuna basarak yükleyin.

* [Pinoo Boards Kütüphanesi Nedir? Nasıl Kurulur ve Kullanılır?](basics/pinoo-boards-library.md)

### Pinoo Moto Sürücüsünü Yükleme

Pinoo Moto kartınızın bilgisayar tarafından tanınması ve kod yüklenebilmesi için USB haberleşme sürücüsünün (CH340 veya CP2102) yüklü olması gerekir.

1. Kartınızı USB kablosu ile bilgisayarınıza bağlayın.
2. Bilgisayarınız kartı otomatik olarak tanımıyorsa, işletim sisteminize uygun güncel CH340 ya da CP2102 Sürücüsünü indirin ve kurun.
3. Kurulum tamamlandıktan sonra Arduino IDE'de Araçlar > Port menüsünde kartınızın bağlı olduğu COM portunu (örneğin COM3 veya `/dev/ttyUSB0`) görebilmeniz gerekir.

### Test Kodunu Karta Yükleme

Her şeyin doğru çalıştığından emin olmak için kartın üzerindeki dahili bileşenleri tetikleyecek basit bir test kodu yükleyelim.

1. Arduino IDE'yi açın ve Araçlar > Kart menüsünden Pinoo Moto kartını seçin.
2. Araçlar > Port kısmından kartınızın bağlı olduğu portu seçtiğinizden emin olun.
3. Dosya > Örnekler > Pinoo Modules > Pinoo\_Moto > Internal\_Components örneğini seçin, ardından yükle butonuna basın.

!!! warning "Dikkat"

    Kodu yüklemeden önce **Araçlar > Kart > Pinoo AVR Boards > Pinoo Moto** seçili olduğundan emin ol. "Arduino Uno" seçersen kod derlenmez ve `Pinoo.h: No such file or directory` hatası alırsın, çünkü Pinoo kütüphanesi yalnızca Pinoo kartları seçiliyken görünür. Bu durumda kartı **Pinoo Moto** olarak değiştir.

### Neler yapabileceğine bakma

Tebrikler! Kurulum adımlarını başarıyla tamamladınız ve ilk kodunuzu Pinoo Moto'ya yüklediniz. Şimdi bu güçlü kartın sınırlarını keşfetme zamanı.

* Zengin Motor Desteği: Kartınızdaki 4 adet güçlü motor sürücü ile aynı anda DC motorlar, servo motorlar veya step motorlar kontrol ederek gelişmiş robotik projeler geliştirebilirsiniz.
* RJ11 Kolaylığı: Lehimleme veya karmaşık kablo bağlantılarıyla uğraşmadan, Pinoo sensör modüllerini RJ11 kapılarına takarak saniyeler içinde çalıştırmaya başlayabilirsiniz.
* Kablosuz Kontrol: Dahili ve harici bluetooth/wifi yuvalarını kullanarak projelerinizi mobil uygulamalar ve internet üzerinden uzaktan kontrol edebilirsiniz.

Bir sonraki adıma geçerek hazır proje şablonlarını ve sensör/motor kütüphane fonksiyonlarının detaylı kullanımlarını inceleyebilirsiniz!

* [Pinoo Moto Kart Şeması](basics/board-map.md)
* [Motor Kanal Haritası](motors/channel-map.md)
* [Dahili Bileşenlerin Kullanımı](onboard/buzzer.md)
* [Modüllerin Kullanımı](modules/led.md)
* [IoT Nedir?](iot/what-is-iot.md)
* [iot.pinoo.io Nedir?](iot/what-is-iot-pinoo-io.md)
* [iot.pinoo.io ile Pinoo Moto Nasıl Kullanılır?](iot/use-with-iot-pinoo-io.md)
* [Sorun Giderme](troubleshooting.md)

</div>

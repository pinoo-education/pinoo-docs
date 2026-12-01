---
icon: material/hand-wave
---

# Hoş Geldin

Pinoo ESP32 Docs'a hoş geldin. Buradan Pinoo ESP32 kartı için hazırlanmış kurulum rehberlerine, modül örneklerine, IoT projelerine ve iot.pinoo.io platformunun kullanımına erişebilirsin.

![Pinoo ESP32 kartı](assets/pinoo-esp32-v1-2.png){ width="420" loading=lazy }

!!! tip "Yeni başlıyorsan"

    Kurulumu, kartı bağlamayı ve ilk kodu adım adım, resimlerle anlatan [Hızlı Başlangıç Kılavuzu](quick-start/index.md)'nu izle. Aşağıdaki adımlar, kurulumu daha önce yapmış olanlar için kısa bir özettir.

<div class="pinoo-steps" markdown>

### Arduino IDE Kurulumu

Pinoo ESP32 kartını metin tabanlı kodlayabilmek için bilgisayarına Arduino IDE yazılımını kurman gerekir.

1. [Arduino Resmi Web Sitesi'ni](https://www.arduino.cc/en/software){ target="_blank" } ziyaret et.
2. İşletim sistemine (Windows, macOS, Linux) uygun en güncel kararlı sürümü indir.
3. İndirdiğin kurulum dosyasını çalıştır, ekrandaki yönergeleri takip ederek kurulumu tamamla.

* [4. Arduino IDE'yi Kur](quick-start/install.md)

### ESP32 ve Pinoo Kart Paketlerini Yükleme

Arduino IDE'nin Pinoo ESP32 kartını tanıması için iki kart paketi gerekir: Espressif'in ESP32 paketi ve Pinoo kart paketi.

1. Arduino IDE'yi aç. **Dosya > Tercihler** (**File > Preferences**) menüsüne gir.
2. **Ek Devre Kartları Yöneticisi URL'leri** (**Additional Boards Manager URLs**) kutusuna şu iki adresi alt alta yapıştır ve **Tamam**'a bas:

    ```text
    https://espressif.github.io/arduino-esp32/package_esp32_index.json
    https://raw.githubusercontent.com/mobilitysoftware/pinoo_boards_arduino/main/package_pinoo_index.json
    ```

3. **Araçlar > Kart > Kart Yöneticisi...** (**Tools > Board > Boards Manager...**) menüsünü aç.
4. Arama çubuğuna `esp32` yaz ve **esp32 by Espressif Systems** paketini kur.
5. Arama çubuğuna `Pinoo` yaz ve **Pinoo ESP32 Boards** paketini kur.

* [4. Arduino IDE'yi Kur (adım adım, resimli)](quick-start/install.md)

### USB Sürücüsünü Yükleme

Kartının bilgisayar tarafından tanınması ve kod yüklenebilmesi için ESP32 modülünün USB haberleşme sürücüsü (CP210x ya da CH340) yüklü olmalıdır.

1. Kartını micro-USB kablosuyla bilgisayarına bağla.
2. Bilgisayarın kartı otomatik tanımıyorsa [CP210x](https://www.silabs.com/developer-tools/usb-to-uart-bridge-vcp-drivers){ target="_blank" } ya da [CH340](https://www.wch-ic.com/downloads/CH341SER_ZIP.html){ target="_blank" } sürücüsünü indirip kur.
3. Kurulum bitince Arduino IDE'de **Araçlar > Port** menüsünde kartının bağlı olduğu portu (örneğin `COM3` ya da `/dev/ttyUSB0`) görebilmen gerekir.

* [5. Kartı Bilgisayara Bağla](quick-start/connect.md)

### Test Kodunu Karta Yükleme

Her şeyin doğru çalıştığından emin olmak için kartın üzerindeki dahili bileşenleri çalıştıran basit bir test kodu yükleyelim.

1. **Araçlar > Kart > Pinoo ESP32 Boards > Pinoo ESP32** kartını seç.
2. **Araçlar > Port** kısmından kartının bağlı olduğu portu seç.
3. **Dosya > Örnekler > Pinoo Modules > Pinoo\_ESP32 > Internal\_Components** örneğini aç ve **Yükle** düğmesine bas.

!!! warning "Dikkat"

    Kodu yüklemeden önce **Araçlar > Kart > Pinoo ESP32 Boards > Pinoo ESP32** seçili olduğundan emin ol. "ESP32 Dev Module" gibi başka bir kart seçersen kod derlenmez ve `Pinoo.h: No such file or directory` hatası alırsın, çünkü Pinoo kütüphanesi yalnızca Pinoo kartları seçiliyken görünür.

* [6. İlk Metin Kodun](quick-start/first-code.md)

### Neler yapabileceğine bakma

Tebrikler! Kurulumu tamamladın ve ilk kodunu Pinoo ESP32'ye yükledin. Şimdi bu kartın neler yapabildiğini keşfetme zamanı.

* **Wi-Fi ve Bluetooth:** Kartın kalbindeki ESP32, internete bağlanabilir ve telefonla Bluetooth üzerinden konuşabilir. Projelerini iot.pinoo.io üzerinden dünyanın her yerinden izleyip kontrol edebilirsin.
* **10 renkli kapı:** Lehim ya da karmaşık kablo bağlantısı olmadan Pinoo modüllerini RJ11 kapılarına takıp saniyeler içinde çalıştırabilirsin. Kapıların renkleri, hangi modülün nereye takılacağını gösterir.
* **Motor sürücü:** Kartın üzerindeki motor sürücüsüyle iki DC motoru ya da bir step motoru doğrudan sürebilirsin.
* **Dahili bileşenler:** İki RGB ışık ve kızılötesi (IR) alıcı kartın üzerinde hazır gelir. Kumandayla kontrol edilen projeler için ek modül gerekmez.

Bir sonraki adıma geçerek kartın kapı haritasını, modüllerin kullanımını ve hazır IoT projelerini inceleyebilirsin.

* [Pinoo ESP32 Kartı Nedir?](basics/what-is-pinoo-esp32.md)
* [Pinoo ESP32 Kart Şeması](basics/board-map.md)
* [Modüllerin Kullanımı](modules/led.md)
* [Wi-Fi Bağlantısı (Provisioning)](iot-projects/wifi-provisioning.md)
* [IoT Projeleri](iot-projects/button-iot.md)
* [IoT Pinoo (iot.pinoo.io) Dokümanları](../iot/index.md)

</div>

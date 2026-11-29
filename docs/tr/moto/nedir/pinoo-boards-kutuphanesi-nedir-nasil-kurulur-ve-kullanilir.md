# Pinoo Boards Kütüphanesi Nedir? Nasıl Kurulur ve Kullanılır?

**Pinoo Boards** kütüphanesi; Pinoo Shield, Pinoo ONE, Pinoo Bricky veya Pinoo Moto kartlarımızın Arduino IDE tarafından tanınmasını, pin haritalarının otomatik olarak eşleşmesini ve gerekli kart dosyalarının yüklenmesini sağlayan resmi kart paketidir.

Arduino IDE üzerine bu paket kurulduktan sonra, Arduino IDE'nin kart yöneticisi üzerinden Pinoo kartlarınızı kolayca seçebilir ve projelerinizi metin tabanlı olarak kodlamaya başlayabilirsiniz.

***

### Kurulum Adımları

<div class="pinoo-steps" markdown>

### Arduino IDE Kurulum Dosyasını İndirin ve Kurun

Arduino'nun resmi indirme sayfasına giderek güncel kararlı sürümü indirin. Hızlı kurulum için Windows kullanıyorsanız "Windows Win 10 and newer, 64 bits" seçeneğini, macOS kullanıyorsanız sisteminize uygun Apple Silicon veya Intel sürümünü indirin: [Arduino Software Resmi İndirme Sayfası](https://www.arduino.cc/en/software)

İndirilen kurulum dosyasını çalıştırın ve lisans sözleşmelerini kabul ederek adımları takip edin. Sürücü (Driver) kurulum uyarıları çıkarsa bunlara mutlaka onay verin.

!!! warning "Dikkat"

    **CH340 Sürücüleri (Drivers):** Pinoo kartları bilgisayarla iletişim kurmak için genellikle CH340 USB-Seri dönüştürücü entegrelerini kullanır. İşletim sisteminiz CH340 sürücüsünü otomatik olarak yüklemezse kartınızı bilgisayara taktığınızda COM portu görünmeyebilir. Bu durumda harici CH340 sürücüsünü kurmanız gerekebilir. CH340 sürücüsünü indirmek için [tıklayınız](https://www.wch-ic.com/downloads/ch341ser_zip.html).

### Pinoo Kart Yöneticisi URL'lerini Ekleyin

Arduino IDE'yi başlatın. İlk açılışta gerekli kütüphanelerin ve temel kart paketlerinin otomatik olarak indirilmesini bekleyin. Ardından:

1. **Dosya (File)** -> **Tercihler (Preferences)** menüsünü açın.
2. **Ek Devre Kartları Yöneticisi URL'leri (Additional Boards Manager URLs)** bölümüne gidin.
3. Kutuya aşağıdaki üç URL adresini de (her biri yeni bir satırda olacak şekilde) yapıştırın:

```url
https://arduino.esp8266.com/stable/package_esp8266com_index.json
https://espressif.github.io/arduino-esp32/package_esp32_index.json
https://raw.githubusercontent.com/mobilitysoftware/pinoo_boards_arduino/main/package_pinoo_index.json
```

4. **Tamam (OK)** butonuna tıklayarak pencereyi kapatın.

!!! info "Bilgi"

    Birden fazla URL eklemek için, kutucuğun en sağındaki küçük pencere ikonuna (metin düzenleme alanı) tıklayarak her bir URL'yi alt alta yeni bir satır olarak ekleyebilirsiniz.

### Pinoo Kart Paketlerini Yükleyin

Kütüphane dosyasını tanıttıktan sonra kart tanımlarını indirmeliyiz:

1. **Araçlar (Tools)** -> **Kart (Board)** -> **Kart Yöneticisi... (Boards Manager...)** menüsüne tıklayın (veya sol menü barındaki devre kartı ikonuna tıklayın).
2. Arama kutusuna **Pinoo** yazın.
3. Karşınıza çıkan **Pinoo AVR Boards** paketini bulun ve **Kur (Install)** butonuna tıklayın. Pinoo Moto yalnızca bu pakete ihtiyaç duyar.

!!! info "Bilgi"

    Başka Pinoo kartları da kullanıyorsan **Pinoo ESP32 Boards** (Pinoo ESP32 için) ve **Pinoo ESP8266 Boards** (Pinoo Moto'ya takılan ESP-01 modülü için) paketlerini de kurabilirsin. IoT bağlantısı için [iot.pinoo.io ile Pinoo Moto Nasıl Kullanılır?](../pinoo-moto-ve-iot-iliskisi/iot.pinoo.io-ile-pinoo-moto-nasil-kullanilir.md) sayfasına bak.

### Kartınızı ve Portunuzu Seçin

Kurulum bittiğinde kartınızı USB kablosu ile bilgisayara bağlayın ve Arduino IDE üzerinden şu adımları uygulayın:

1. **Araçlar (Tools)** -> **Kart (Board)** -> **Pinoo** sekmesi altından kullandığınız kartı seçin (Örn: _Pinoo Moto_, _Pinoo ONE_, _Pinoo ESP32_ vb.).
2. **Araçlar (Tools)** -> **Port** menüsünden kartınızın bağlı olduğu COM portunu (Örn: _COM3_, _COM4_ veya macOS için _wchusbserial..._) seçin.

Seçimler tamamlandıktan sonra kod yüklemeye hazırsınız!

!!! warning "Dikkat"

    Pinoo Moto için kart olarak mutlaka **Pinoo Moto** seçilmelidir. Genel "Arduino Uno" seçilirse kod derlenmez (`Pinoo.h: No such file or directory`). **Pinoo ONE** seçilirse kod derlenir ama SDK kartı Pinoo ONE sanır ve motor kanalları çalışmaz.

</div>

***

### Kurulum ve Sürücü Sorun Giderme Kılavuzu

Kartınızı USB kablosuyla bilgisayara bağladığınızda port listesinde kartınız görünmüyorsa ya da kart yöneticisinde paket çıkmıyorsa aşağıdaki adımları kontrol edin:

1. **Kablo Kontrolü:** Kullandığınız kablonun sadece şarj kablosu değil, **veri aktarım kablosu (data kablosu)** olduğundan emin olun.
2. **Aygıt Yöneticisi:** Bilgisayarınızın Aygıt Yöneticisi'ni açarak **Bağlantı Noktaları (COM ve LPT)** altında kartınızın tanınıp tanınmadığını kontrol edin. Sarı ünlem işareti varsa veya aygıt görünmüyorsa CH340 sürücüsünü manuel kurun. [CH340 Sürücü İndirme Sayfası](https://www.wch-ic.com/downloads/ch341ser_zip.html)
3. **İnternet Bağlantısı:** Kart Yöneticisi'nde "Pinoo" aramasında paket çıkmıyorsa, Ek Kart Yöneticisi URL'sini eksiksiz kopyaladığınızdan ve internet bağlantınızın çalıştığından emin olun.

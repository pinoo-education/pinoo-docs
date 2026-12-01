---
icon: material/package-variant
---

# Pinoo Boards Kütüphanesi Nedir? Nasıl Kurulur ve Kullanılır?

**Pinoo Boards** kütüphanesi; Pinoo Shield, Pinoo ONE, Pinoo Bricky veya Pinoo Moto kartlarımızın Arduino IDE tarafından tanınmasını, pin haritalarının otomatik olarak eşleşmesini ve gerekli kart dosyalarının yüklenmesini sağlayan resmi kart paketidir.

Arduino IDE üzerine bu paket kurulduktan sonra, Arduino IDE'nin kart yöneticisi üzerinden Pinoo kartlarını kolayca seçebilir ve projelerini metin tabanlı olarak kodlamaya başlayabilirsin.

***

### Kurulum Adımları

<div class="pinoo-steps" markdown>

### Arduino IDE Kurulum Dosyasını İndir ve Kur

Arduino'nun resmi indirme sayfasına giderek güncel kararlı sürümü indir. Hızlı kurulum için Windows kullanıyorsan "Windows Win 10 and newer, 64 bits" seçeneğini, macOS kullanıyorsan sistemine uygun Apple Silicon veya Intel sürümünü indir: [Arduino Software Resmi İndirme Sayfası](https://www.arduino.cc/en/software)

İndirilen kurulum dosyasını çalıştır ve lisans sözleşmelerini kabul ederek adımları takip et. Sürücü (Driver) kurulum uyarıları çıkarsa bunlara mutlaka onay ver.

!!! warning "Dikkat"

    **CH340 Sürücüleri (Drivers):** Pinoo kartları bilgisayarla iletişim kurmak için genellikle CH340 USB-Seri dönüştürücü entegrelerini kullanır. İşletim sistemin CH340 sürücüsünü otomatik olarak yüklemezse kartını bilgisayara taktığında COM portu görünmeyebilir. Bu durumda harici CH340 sürücüsünü kurman gerekebilir. CH340 sürücüsünü indirmek için [tıkla](https://www.wch-ic.com/downloads/ch341ser_zip.html).

### Pinoo Kart Yöneticisi URL'lerini Ekle

Arduino IDE'yi başlat. İlk açılışta gerekli kütüphanelerin ve temel kart paketlerinin otomatik olarak indirilmesini bekle. Ardından:

1. **Dosya (File)** -> **Tercihler (Preferences)** menüsünü aç.
2. **Ek Devre Kartları Yöneticisi URL'leri (Additional Boards Manager URLs)** bölümüne git.
3. Kutuya aşağıdaki üç URL adresini de (her biri yeni bir satırda olacak şekilde) yapıştır:

```url
https://arduino.esp8266.com/stable/package_esp8266com_index.json
https://espressif.github.io/arduino-esp32/package_esp32_index.json
https://raw.githubusercontent.com/mobilitysoftware/pinoo_boards_arduino/main/package_pinoo_index.json
```

4. **Tamam (OK)** butonuna tıklayarak pencereyi kapat.

!!! info "Bilgi"

    Birden fazla URL eklemek için, kutucuğun en sağındaki küçük pencere ikonuna (metin düzenleme alanı) tıklayarak her bir URL'yi alt alta yeni bir satır olarak ekleyebilirsin.

### Pinoo Kart Paketlerini Yükle

Kütüphane dosyasını tanıttıktan sonra kart tanımlarını indirmeliyiz:

1. **Araçlar (Tools)** -> **Kart (Board)** -> **Kart Yöneticisi... (Boards Manager...)** menüsüne tıkla (veya sol menü barındaki devre kartı ikonuna tıkla).
2. Arama kutusuna **Pinoo** yaz.
3. Karşına çıkan **Pinoo AVR Boards** paketini bul ve **Kur (Install)** butonuna tıkla. Pinoo Moto yalnızca bu pakete ihtiyaç duyar.

!!! info "Bilgi"

    Başka Pinoo kartları da kullanıyorsan **Pinoo ESP32 Boards** (Pinoo ESP32 için) ve **Pinoo ESP8266 Boards** (Pinoo Moto'ya takılan ESP-01 modülü için) paketlerini de kurabilirsin. IoT bağlantısı için [iot.pinoo.io ile Pinoo Moto Nasıl Kullanılır?](../iot/use-with-iot-pinoo-io.md) sayfasına bak.

### Kartını ve Portunu Seç

Kurulum bittiğinde kartını USB kablosu ile bilgisayara bağla ve Arduino IDE üzerinden şu adımları uygula:

1. **Araçlar (Tools)** -> **Kart (Board)** -> **Pinoo** sekmesi altından kullandığın kartı seç (Örn: _Pinoo Moto_, _Pinoo ONE_, _Pinoo ESP32_ vb.).
2. **Araçlar (Tools)** -> **Port** menüsünden kartının bağlı olduğu COM portunu (Örn: _COM3_, _COM4_ veya macOS için _wchusbserial..._) seç.

Seçimler tamamlandıktan sonra kod yüklemeye hazırsın!

!!! warning "Dikkat"

    Pinoo Moto için kart olarak mutlaka **Pinoo Moto** seçilmelidir. Genel "Arduino Uno" seçilirse kod derlenmez (`Pinoo.h: No such file or directory`). **Pinoo ONE** seçilirse kod derlenir ama SDK kartı Pinoo ONE sanır ve motor kanalları çalışmaz.

</div>

***

### Kurulum ve Sürücü Sorun Giderme Kılavuzu

Kartını USB kablosuyla bilgisayara bağladığında port listesinde kartın görünmüyorsa ya da kart yöneticisinde paket çıkmıyorsa aşağıdaki adımları kontrol et:

1. **Kablo Kontrolü:** Kullandığın kablonun sadece şarj kablosu değil, **veri aktarım kablosu (data kablosu)** olduğundan emin ol.
2. **Aygıt Yöneticisi:** Bilgisayarının Aygıt Yöneticisi'ni açarak **Bağlantı Noktaları (COM ve LPT)** altında kartının tanınıp tanınmadığını kontrol et. Sarı ünlem işareti varsa veya aygıt görünmüyorsa CH340 sürücüsünü manuel kur. [CH340 Sürücü İndirme Sayfası](https://www.wch-ic.com/downloads/ch341ser_zip.html)
3. **İnternet Bağlantısı:** Kart Yöneticisi'nde "Pinoo" aramasında paket çıkmıyorsa, Ek Kart Yöneticisi URL'sini eksiksiz kopyaladığından ve internet bağlantının çalıştığından emin ol.

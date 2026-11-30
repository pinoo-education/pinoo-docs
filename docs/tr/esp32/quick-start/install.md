---
icon: material/download
---

# 4. Arduino IDE'yi Kur

!!! abstract "Bir sonraki seviye: yazarak kodlama"

    Bloklarla programlamayı öğrendin. Şimdi aynı şeyleri **yazarak** yapacağız. Bloklardaki **C++** sekmesinde gördüğün yazılar tam olarak bu. Yazarak kodlama ilk başta biraz daha zor gelir, ama bloklarda olmayan her şeyi yapabilmeni sağlar.

    Bloklarla devam etmek istersen bu bölümü atlayabilirsin.

Kartına yazarak kod göndermek için bilgisayarına iki şey kuracağız:

1. **Arduino IDE**: Kodunu yazacağın program. Bir yazı defteri gibi düşün, ama kart için.
2. **Pinoo ESP32 paketi**: Arduino IDE'ye Pinoo ESP32 kartını tanıtan ek parça.

Bu adımları **yalnız bir kez** yaparsın. Bir dahaki sefere doğrudan kod yazmaya geçebilirsin.

<div class="pinoo-steps" markdown>

### Arduino IDE'yi indir

[arduino.cc/en/software](https://www.arduino.cc/en/software){ target="_blank" } adresine git. Bilgisayarına uygun olanı seç:

=== ":fontawesome-brands-windows: Windows"

    **Windows Win 10 and newer, 64 bits** yazan bağlantıya tıkla.

=== ":fontawesome-brands-apple: macOS"

    Mac'in yeniyse (M1, M2, M3…) **Apple Silicon**, eskiyse **Intel** sürümünü seç. Emin değilsen sol üstteki :fontawesome-brands-apple: menüsünden **Bu Mac Hakkında**'ya bak.

=== ":fontawesome-brands-linux: Linux"

    **Linux AppImage 64 bits** sürümünü indir.

Açılan sayfa bağış isteyebilir. Bağış yapmadan indirmek için **Just Download** düğmesine bas.

### Arduino IDE'yi kur

İnen dosyayı çift tıklayarak aç. Kurulum sırasında:

* **I Agree** (Kabul ediyorum) ve **Next** (İleri) düğmelerine basarak ilerle.
* "Bu sürücüyü yüklemek istiyor musunuz?" gibi bir soru çıkarsa **Yükle** de. Bu sürücüler kartının bilgisayarla konuşmasını sağlar.

Kurulum bitince Arduino IDE'yi aç. İlk açılışta birkaç dakika bir şeyler indirebilir, bekle.

!!! tip "Menüler Türkçe olsun mu?"

    **File > Preferences** penceresinde **Language** kutusundan **Türkçe**'yi seçip **OK**'a bas. Bu kılavuzda menü adlarını hem Türkçe hem İngilizce yazdık.

### Pinoo'nun adresini ekle

Arduino IDE'ye Pinoo paketlerini nerede bulacağını söyleyeceğiz.

1. **Dosya > Tercihler** (**File > Preferences**) menüsünü aç.
2. **Ek Devre Kartları Yöneticisi URL'leri** (**Additional boards manager URLs**) kutusunun sağındaki küçük pencere simgesine :material-application-edit-outline: tıkla.
3. Açılan kutuya şu **iki satırı** kopyalayıp yapıştır (sağ üstteki :material-content-copy: düğmesiyle kopyalayabilirsin):

    ```text
    https://espressif.github.io/arduino-esp32/package_esp32_index.json
    https://raw.githubusercontent.com/mobilitysoftware/pinoo_boards_arduino/main/package_pinoo_index.json
    ```

4. İki kez **Tamam** (**OK**) düğmesine bas.

!!! info "Bu adresler ne işe yarıyor?"

    Birincisi ESP32'nin temel dosyalarının, ikincisi Pinoo kartlarının adresi. Telefonuna uygulama mağazası eklemek gibi düşünebilirsin.

### ESP32 paketini kur

1. Soldaki menüden **Kart Yöneticisi** simgesine :material-developer-board: tıkla. (Ya da **Araçlar > Kart > Kart Yöneticisi**.)
2. Arama kutusuna **esp32** yaz.
3. **esp32 by Espressif Systems** paketini bul ve **YÜKLE** (**INSTALL**) düğmesine bas.

!!! warning "Biraz uzun sürebilir"

    Bu paket büyüktür (birkaç yüz MB). İnternetine göre 5-10 dakika sürebilir. Alttaki çubuk dolarken programı kapatma.

### Pinoo ESP32 paketini kur

1. Aynı arama kutusuna bu kez **Pinoo** yaz.
2. **Pinoo ESP32 Boards** paketini bul ve **YÜKLE** düğmesine bas.

Paketin yanında **INSTALLED** (**YÜKLENDİ**) yazısını görünce bu adım tamam! :tada:

</div>

!!! success "Kontrol et"

    **Araçlar > Kart** (**Tools > Board**) menüsünü aç. Listede **Pinoo ESP32 Boards** görüyorsan her şey yolunda.

??? question "Pinoo ESP32 Boards listede çıkmıyor"

    * Adresleri yapıştırırken başında ya da sonunda boşluk kalmış olabilir. **Tercihler** penceresini tekrar açıp kontrol et.
    * Arduino IDE'yi kapatıp yeniden aç, sonra Kart Yöneticisi'nde tekrar **Pinoo** ara.
    * İnternet bağlantını kontrol et.

[:material-arrow-right-circle: Sıradaki adım: 5. Kartı Bilgisayara Bağla](connect.md){ .md-button .md-button--primary }

---
icon: material/download
---

# 2. Arduino IDE'yi Kur

Kartına kod göndermek için bilgisayarına iki şey kuracağız:

1. **Arduino IDE**: Kodunu yazacağın program. Bir yazı defteri gibi düşün, ama kart için.
2. **Pinoo AVR Boards paketi**: Arduino IDE'ye Pinoo Moto kartını tanıtan ek parça.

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
3. Açılan kutuya şu satırı kopyalayıp yapıştır (sağ üstteki :material-content-copy: düğmesiyle kopyalayabilirsin):

    ```text
    https://raw.githubusercontent.com/mobilitysoftware/pinoo_boards_arduino/main/package_pinoo_index.json
    ```

4. İki kez **Tamam** (**OK**) düğmesine bas.

!!! info "Pinoo ESP32 de kullanıyorsan"
    Aynı kutuda ESP32 için başka bir adres de olabilir. Satırları silme; her adres ayrı bir satırda durabilir.

### Pinoo AVR Boards paketini kur

1. Soldaki menüden **Kart Yöneticisi** simgesine :material-developer-board: tıkla. (Ya da **Araçlar > Kart > Kart Yöneticisi**.)
2. Arama kutusuna **Pinoo** yaz.
3. **Pinoo AVR Boards** paketini bul ve **YÜKLE** (**INSTALL**) düğmesine bas.

Paketin yanında **INSTALLED** (**YÜKLENDİ**) yazısını görünce bu adım tamam! :tada:

</div>

!!! success "Kontrol et"

    **Araçlar > Kart** (**Tools > Board**) menüsünü aç. Listede **Pinoo AVR Boards** görüyorsan her şey yolunda.

??? question "Pinoo AVR Boards listede çıkmıyor"

    * Adresi yapıştırırken başında ya da sonunda boşluk kalmış olabilir. **Tercihler** penceresini tekrar açıp kontrol et.
    * Arduino IDE'yi kapatıp yeniden aç, sonra Kart Yöneticisi'nde tekrar **Pinoo** ara.
    * İnternet bağlantını kontrol et.

[:material-arrow-right-circle: Sıradaki adım: 3. Kartı Bilgisayara Bağla](connect.md){ .md-button .md-button--primary }

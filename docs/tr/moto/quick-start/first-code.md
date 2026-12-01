---
icon: material/code-braces
---

# 4. İlk Kodun

Kartının üzerindeki iki renkli ışığı (RGB1 ve RGB2) **kırmızı, yeşil, mavi** sırasıyla yakacağız. Kart açılınca da buzzer kısa bir "bip" sesi çıkaracak.

## Kod nasıl çalışır?

Her Arduino kodu iki bölümden oluşur:

```mermaid
flowchart LR
  A(["Kart açılır"]) --> B["setup()<br/>Bir kez çalışır<br/><i>Sabah hazırlığı gibi</i>"]
  B --> C["loop()<br/>Sürekli tekrar eder<br/><i>Her gün yaptığın işler gibi</i>"]
  C --> C
```

* **`setup()`**: Kart açılınca **yalnız bir kez** çalışır. Hazırlık yapılır: "ışıkları hazırla" gibi.
* **`loop()`**: Ardından **durmadan, tekrar tekrar** çalışır. Asıl iş burada yapılır.

## Kodu yaz

Arduino IDE'de yeni bir sayfa aç: **Dosya > Yeni** (**File > New Sketch**). İçindeki her şeyi sil ve aşağıdaki kodu yapıştır.

```cpp title="RenkRenk.ino"
#include <Pinoo.h>   // Pinoo kütüphanesini çağır

// Kartın üzerindeki 2 renkli ışık (RGB1 ve RGB2)
Pinoo_RgbLed isiklar(PINOO_INTERNAL_RGB, 2);
// Kartın üzerindeki buzzer
Pinoo_Buzzer buzzer(PINOO_INTERNAL_BUZZER, PASSIVE_BUZZER);

void setup() {
  isiklar.begin();            // Işıkları hazırla
  isiklar.setBrightness(40);  // Parlaklık: 0 (kapalı) ile 255 (çok parlak) arası
  buzzer.begin();
  buzzer.playTone(880, 200);  // Açılışta kısa bir "bip" (880 Hz, 200 milisaniye)
}

void loop() {
  isiklar.setColorAll(255, 0, 0);  // Kırmızı yak
  delay(1000);                     // 1 saniye bekle

  isiklar.setColorAll(0, 255, 0);  // Yeşil yak
  delay(1000);

  isiklar.setColorAll(0, 0, 255);  // Mavi yak
  delay(1000);
}
```

!!! info "Üç sayı ne anlatıyor?"

    `setColorAll(255, 0, 0)` içindeki üç sayı sırasıyla **kırmızı, yeşil ve mavi** ışığın ne kadar güçlü yanacağını söyler. Her biri 0 ile 255 arasındadır. Boyaları karıştırır gibi ışıkları karıştırırsın!

## Kodu karta yükle

<div class="pinoo-steps" markdown>

### Kaydet

**Dosya > Kaydet** (**File > Save**) ile kodunu kaydet. Adını **RenkRenk** koyabilirsin.

### Doğrula :material-check:

Üst çubuktaki **✓ Doğrula** (**Verify**) düğmesine bas. Alttaki çıktı penceresinde `Sketch uses ... bytes` ile başlayan bir yazı görürsen kodunda hata yok demektir.

### Yükle :material-arrow-right:

**→ Yükle** (**Upload**) düğmesine bas. Kod kablo üzerinden kartına gider. Altta **Done uploading** (**Yükleme tamamlandı**) yazısını görünce yükleme bitti! :tada:

</div>

## Ne olmalı?

Kart bir kez **"bip"** der, sonra iki ışığı **kırmızı → yeşil → mavi** sırasıyla yanar ve bu sonsuza kadar tekrar eder. :red_circle: :green_circle: :blue_circle:

Tebrikler, ilk kodunu yazdın ve karta yükledin! :partying_face:

## Deneyerek öğren

??? example "Deney 1: Başka renkler"

    `255, 255, 0` sarı, `255, 100, 0` turuncu, `150, 0, 255` mor, `0, 0, 0` kapalı demektir. Sayıları değiştir ve kodu yeniden yükle.

??? example "Deney 2: Başka bir nota"

    `playTone(880, 200)` içindeki `880`'i değiştir. Küçük sayılar kalın, büyük sayılar ince ses çıkarır. `262` "do" notasıdır.

## Bir sorun mu çıktı?

??? question "“Pinoo.h: No such file or directory” hatası"

    Kart olarak **Pinoo Moto** seçili değil ya da Pinoo paketi kurulmamış. [2. adıma](install.md) ve [3. adımdaki kart seçimine](connect.md) dön.

??? question "“avrdude: ... not in sync” ya da “programmer is not responding”"

    Port yanlış seçilmiş ya da kablo veri taşımıyor. **Araçlar > Port** menüsünden doğru portu seç, olmazsa başka bir kablo dene. Kartın üzerinde **ESP-01** modülü takılıysa çıkar: kod yüklenirken aynı hattı kullanır.

[:material-arrow-right-circle: Sıradaki adım: 5. İlk Modülün](first-module.md){ .md-button .md-button--primary }

---
icon: material/cellphone
---

# Blynk ile Telefondan Pinoo'yu Yönetin

![](../assets/image-92.png){ loading=lazy }

## Blynk IoT ile Pinoo Kartını Telefonla Kontrol Et!

> **Nerede olursan ol, telefonundan Pinoo kartına komut ver!**

***

### Bu Projede Ne Yapıyoruz?

Bu projede:

**Pinoo ESP32** kartımıza bir **LED** bağlayacağız<br>
Bu LED’i **cep telefonumuzdaki Blynk uygulamasından açıp kapatacağız**<br>
Üstelik bunu **evde olmadan**, **dünyanın herhangi bir yerinden** yapacağız!

***

### Gerekli Malzemeler

* Pinoo ESP32 kartı
* 1 adet LED
* Bilgisayar (Arduino IDE yüklü)
* Akıllı telefon (Blynk uygulaması yüklü)

***

Videomuzu izleyerek kurulum adımlarını anlayabilirsiniz.

### 1. Blynk Hesabı Oluşturma

#### &#x20;[https://blynk.cloud](https://blynk.cloud) adresine git

#### Veya telefona **Blynk IoT** uygulamasını indir

* Hesap oluştur (e-posta ve şifreyle)
* E-posta doğrulaması istenirse, gelen kutunu kontrol et ✅

***

### &#x20;2. Web Üzerinden Cihaz Oluşturma

#### Giriş yaptıktan sonra:

1. Sol menüden **Devices** sekmesine tıkla
2. Sağ üstten **New Device** butonuna tıkla
![](../assets/ekran-goruntusu-2025-07-04-112638.png){ width="375" loading=lazy }
![](../assets/ekran-goruntusu-2025-07-04-112718.png){ width="375" loading=lazy }
1. “**Create New**” → “**ESP32**” seç
![](../assets/ekran-goruntusu-2025-07-04-112813.png){ width="375" loading=lazy }
![](../assets/ekran-goruntusu-2025-07-04-112912.png){ width="375" loading=lazy }
1. Açılan listeden:<br>
   `Blink an LED with ESP32 (with WiFi provisioning & OTA)` projesini seç
2. Sağ üstteki “**Use Blueprint**” butonuna tıkla
![](../assets/ekran-goruntusu-2025-07-04-112954.png){ width="375" loading=lazy }
1. Sağ altta “**Example code**” → “**Download Project**” butonuna bas
![](../assets/ekran-goruntusu-2025-07-04-113038.png){ width="375" loading=lazy }
İnecek olan `.ZIP` dosyasını klasöre çıkar.

***

### 3. Örnek Kodu Ayarla

#### `.ino` uzantılı dosyayı Arduino IDE ile aç

![](../assets/ekran-goruntusu-2025-07-04-113203.png){ loading=lazy }

#### &#x20;Değiştirilecek alanlar:

Blynk sitesinde **Activate Device** butonuna bas →<br>
Açılan ekrandaki bilgileri kopyala:

```cpp
#define BLYNK_TEMPLATE_ID "TMPxxxxxx"
#define BLYNK_TEMPLATE_NAME "Device"
```

&#x20;Bunları `.ino` dosyasındaki yerle **değiştir**.

![](../assets/ekran-goruntusu-2025-07-04-113327.png){ loading=lazy }

***

### &#x20;4. LED'i Bağla ve Pin Numarasını Ayarla

Koddaki şu satırı bul:

```cpp
#define LED_PIN 2
```

ve şu şekilde değiştir:

```cpp
#define LED_PIN 16
```

📌 Artık LED’imiz **1. kapıya** (GPIO16) bağlı.

***

### 5. Kütüphane ve Sürücü Kurulumu

#### Arduino IDE içinde:

**Blynk Kütüphanesi:**

1. Araç çubuğundan **Sketch > Include Library > Manage Libraries**
2. Arama kısmına **Blynk** yaz
3. Sürüm: `1.3.0` olanı seç ve kur
![](../assets/ekran-goruntusu-2025-07-04-113720.png){ width="175" loading=lazy }
**🔌 ESP32 Kart Sürücüsü:**

1. Araçlar > Kart > Kart Yöneticisi
2. "ESP32" yaz
3. Sürüm: `2.0.11` olanı seç ve kur

***

### 6. Kodu Yükle

* USB kablosu ile Pinoo kartını bilgisayara bağla
* Arduino IDE’de **araçlar menüsünden kart olarak ESP32 Dev Module** seç
* **Doğru port**u seçtiğinden emin ol
* “Upload” (Yükle) butonuna bas

Kod karta yüklenecek!

***

### &#x20;7. Telefon Uygulaması ile Kurulum

1. **Blynk IoT** uygulamasını aç
2. Hesabınla giriş yap
3. “**Add New Device**” butonuna tıkla
4. “**Scan QR Code**” seçeneğine bas
5. Bilgisayardaki Blynk sitesindeki **QR kodu telefonla okut**
![](../assets/ekran-goruntusu-2025-07-04-112954-1.png){ width="375" loading=lazy }
![](../assets/ekran-goruntusu-2025-07-04-113940.png){ width="375" loading=lazy }
![](../assets/ekran-goruntusu-2025-07-04-114042.png){ width="375" loading=lazy }
#### &#x20;Uygulama senden:

* **Konum izni**
* **Yakındaki cihazlara erişim izni** ister → Hepsine “**İzin ver**”

6. Wi-Fi ağını seç ve şifreni gir
7. Kurulum tamamlandığında kart otomatik bağlanır

***

### Artık Ne Yapabilirim?

* Uygulama ekranında bir **buton** olacak
* Bu butona tıkladığında **LED açılır**
* Tekrar tıklarsan **LED kapanır**

Ve bunların hepsi **uzaktan**, internetle çalışır!

***

### Güvenlik ve Uyarılar

* Wi-Fi şifreni doğru girmezsen bağlantı kurulmaz
* Blynk’e bağlanamıyorsan Wi-Fi 5GHz değil 2.4GHz olmalı
* Kartın bağlı olduğu port doğru seçilmeli

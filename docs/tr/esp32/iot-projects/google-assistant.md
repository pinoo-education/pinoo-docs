---
icon: material/google-assistant
---

# Google Asistan ile Pinoo'yu Kontrol Etmek

## Google Asistan ile Pinoo Röle Kontrolü

***

### Projeyi Anlayalım

Bu çalışmada amacımız:

&#x20;Pinoo ESP32 kartımıza bağlı bir **röleyi**<br>
**Google Asistan** komutuyla<br>
**internetten (IFTTT üzerinden)** açıp kapatmak

Bunu şu şekilde düşünebilirsin:

> “Hey Google, activate relay” diyorsun → Google bunu IFTTT’ye iletiyor →<br>
> IFTTT, iot.pinoo.io üzerinden Pinoo kartına komut gönderiyor →<br>
> Röle açılıyor&#x20;

***

### 🔧 Gerekli Araçlar

* Akıllı telefon (Google Asistan yüklü)
* IFTTT hesabı
* iot.pinoo.io hesabı
* Röle modülü ve Pinoo ESP32 kartı
* Aktif internet bağlantısı

***

### Videoyu izleyerek adımları anlayabilirsiniz.

<div class="pinoo-video"><iframe src="https://www.youtube-nocookie.com/embed/1dvYPkM-QpQ" title="Video" loading="lazy" allowfullscreen></iframe></div>

### 1. IFTTT Üzerinden Komut Oluşturma

#### IFTTT sitesine git → [https://ifttt.com](https://ifttt.com)

Hesabına giriş yap veya yeni hesap oluştur.

#### "If This" Kısmı: Google Assistant

1. “**Create**” butonuna tıkla
2. “**If This**” kısmına bas
3. Arama kutusuna "**Google Assistant**" yaz → seç
4. Aşağıdan "**Say a phrase with a text ingredient**" seçeneğini **değil**, "**Add Scene**" seçeneğini seç

#### 🎙 Scene oluşturma:

* **Scene name**: `relay`<br>
  (Asistana “Hey Google, activate relay” diyerek çağıracağız)
* Diğer alanları boş bırak
* **Create trigger** butonuna bas

***

### "Then That" Kısmı: Webhook (Pinoo’ya Komut Gönderme)

1. Arama kutusuna **webhooks** yaz
2. “**Make a web request**” butonuna tıkla

#### Alanları şöyle doldur:

* **URL**:

```
https://iot.pinoo.io/api/plugins/rpc/twoway/<cihaz-kimliği>
```

`<cihaz-kimliği>` kısmını şimdi nasıl alacağını öğreneceksin!

* **Method**: `POST`
* **Content Type**: `application/json`
* **Body**:

```json
{
  "method": "roleKontrol",
  "params": true
}
```

Bu, kartımıza `"roleKontrol"` adında bir komut gönderir ve `"true"` ile röleyi **açar**.

***

### 2. Cihaz Kimliği ve JWT Token Almak

#### Cihaz Kimliği Nedir?

Cihaz Kimliği, IoT platformunda her cihaza özgü olarak atanmış benzersiz bir tanımlayıcıdır. Bu kimlik, cihazlar arasında iletişimi ve yönetimi kolaylaştırmak için kullanılır. Aynı zamanda, cihazın güvenli bir şekilde tanınmasını sağlar ve sistemde doğru cihazla iletişim kurulduğunu garanti eder.

#### JWT Token Nedir?

JWT (JSON Web Token) Token ise kullanıcı yetkilendirmesi için kullanılan bir güvenlik anahtarıdır. Genellikle bir giriş işlemi sonucunda sunucudan alınarak, yetkilendirilmiş işlemler için HTTP isteklerinde kullanılır. Bu token, kullanıcının kimliğini doğrularken, iletilen verilerin bütünlüğünü ve doğruluğunu da güvence altına alır.

#### Cihaz kimliğini almak için:

1. [https://iot.pinoo.io](https://iot.pinoo.io) sitesine giriş yap
2. Sol menüden **Cihazlar** sekmesine git
3. Röleli kartına tıkla
4. Açılan sayfada "**Cihaz Kimliğini Kopyala**" butonuna tıkla
5. Bu kimliği **IFTTT Webhook URL kısmındaki `<cihaz-kimliği>` yerine yapıştır**

***

#### JWT Token almak için:

1. iot.pinoo.io'da sağ üstten profil simgesine tıkla
2. "**Copy JWT Token**" butonuna bas
3. IFTTT ekranında **"Add Header"** seçeneğini kullanarak aşağıdaki gibi ekle:

| Header Key    | Header Value                       |
| ------------- | ---------------------------------- |
| Authorization | Bearer `BURAYA_KOPYALADIĞIN_TOKEN` |

***

### 3. Komutu Kaydet ve Test Et

1. Webhook ekranındaki tüm bilgileri doldurduktan sonra:<br>
   → **Create action** butonuna tıkla<br>
   → Ardından **Continue**<br>
   → Son olarak **Finish**

🎉 İlk applet’iniz tamamlandı!

***

### 4. Röleyi Kapatmak İçin İkinci Applet

Yukarıdaki adımları **aynen tekrar edin**, yalnızca şu farkla:

#### Scene Name:

```
relay off
```

#### Body kısmı:

```json
{
  "method": "roleKontrol",
  "params": false
}
```

Bu komutla röleyi **kapatmış** olursun.

***

### Videoyu izleyerek adımları anlayabilirsiniz.

<div class="pinoo-video pinoo-video--short"><iframe src="https://www.youtube-nocookie.com/embed/IvZwiqel6Mw" title="Video" loading="lazy" allowfullscreen></iframe></div>

### 5. Google Home Uygulamasıyla Eşleştir

1. **Google Home** uygulamasını telefonunuza indirin
2. Google hesabınızla giriş yapın
3. Ayarlarda **IFTTT bağlama seçeneğini** bulun (Aygıtlar kısmında)
4. IFTTT hesabınızı Google hesabınıza bağlayın
5. Sesli komutları test edin

***

### Şimdi Ne Yapabilirim?

Google Asistan’a şöyle diyebilirsin:

* 👉 **“Hey Google, activate relay”** → Röle AÇ
* 👉 **“Hey Google, activate relay off”** → Röle KAPAT

🎉 Artık evdeki bir lambayı, fanı veya motoru **sadece sesinle** kontrol ediyorsun!

***

### Güvenlik Notu

* Röle üzerinden 220V cihaz kontrol ediyorsan, **izolasyonlu röle modülü** kullan
* Kablolamada uzman biriyle çalış
* Webhook bağlantılarında token’i kimseyle paylaşma

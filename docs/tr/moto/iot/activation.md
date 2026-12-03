---
icon: material/shield-check-outline
---

# Pinoo Moto Aktivasyonu

### Aktivasyon nedir?

Aktivasyon, Pinoo Moto'nu **iot.pinoo.io hesabına bağlama** işlemidir. **Pinoo Kontrol Merkezi** uygulaması bunu senin için yapar:

* Kartın seri numarasını okur,
* Kartı e-posta adresine bağlar ve iot.pinoo.io'da cihazını oluşturur,
* Cihazın **anahtarını (token)** karta yazar.

Aktivasyondan sonra token'ı elle kopyalayıp yapıştırman gerekmez. ESP-01 modülü token'ı Pinoo Moto'dan kendisi alır.

!!! info "Aktivasyon Bluetooth ile yapılır"
    Uygulama karta Pinoo Moto'nun **dahili Bluetooth modülü (JDY-23)** üzerinden bağlanır. Wi-Fi aktivasyonda kullanılmaz; Wi-Fi yalnız verileri iot.pinoo.io'ya göndermek içindir.

### Neler gerekli?

* Pinoo Moto ve USB kablosu
* Bluetooth'u olan bir telefon ya da bilgisayar
* **Pinoo Kontrol Merkezi**: telefon uygulaması ya da bilgisayarda **Chrome** veya **Edge** ile açılan [web sürümü](https://pinoo-education.github.io/pinoo-control-center/) (Firefox ve Safari tarayıcıda Bluetooth desteklemez)
* E-postalarını okuyabildiğin bir e-posta adresi

<div class="pinoo-steps" markdown>

### Karta yazılımı yükle

Arduino IDE'de **Dosya > Örnekler > Pinoo > Pinoo\_Moto > ThingsBoard\_ESP01 > PinooMoto\_ThingsBoard\_Client** örneğini aç ve Pinoo Moto'ya yükle. Kodun tamamı ve açıklaması [Veriyi iot.pinoo.io'da Göster](show-data-on-iot-pinoo-io.md) sayfasında.

!!! warning "Dikkat"
    Kodu USB ile yüklerken **ESP-01 modülünü soketinden çıkar**. Yükleme bitince geri tak.

### Pinoo Kontrol Merkezi'ni aç

Uygulamanın ana sayfasında **Kart Aktivasyonu**'na dokun. "Hangi kartı etkinleştiriyorsun?" sorusunda **Pinoo Moto**'yu seç ve **Devam**'a bas.

### Karta bağlan

Pinoo Moto'yu aç. **Kartı seç** düğmesine bas. Açılan listede kart **JDY-23** adıyla görünür; onu seç.

Bağlantı kurulunca uygulama kartın **seri numarasını** gösterir. **Devam**'a bas.

### E-posta adresini yaz

E-posta adresini yaz ve **Kod gönder**'e bas. Bu adrese 6 haneli bir doğrulama kodu gelir. Gelmezse istenmeyen (spam) klasörüne bak.

### Kodu gir

6 haneli kodu yaz ve **Etkinleştir**'e bas. Kodun süresi dolarsa **Yeni kod gönder** ile yenisini isteyebilirsin.

### Anahtar karta yazılır

Uygulama token'ı Pinoo Moto'ya kaydeder. Bu sırada **kartı kapatma**. "Kart ... hesabına bağlandı ve anahtar karta yazıldı" yazısını görünce aktivasyon tamamdır.

</div>

### Aktivasyondan sonra

1. ESP-01 modülüne **ESP01\_ThingsBoard\_Firmware** yüklü olmalı. Nasıl yükleneceği [iot.pinoo.io ile Kullanım](use-with-iot-pinoo-io.md) sayfasında.
2. ESP-01'i Pinoo Moto'ya tak ve kartı aç. Pinoo Moto token'ı ESP-01'e kendiliğinden gönderir.
3. ESP-01 ilk açılışta Wi-Fi kurulum moduna girer. Telefonunla **Pinoo\_Moto\_IoT\_XXXX** ağına bağlan, açılan sayfada evinin Wi-Fi ağını seç ve şifresini yaz. **Token kutusunu boş bırak.**
4. [iot.pinoo.io](https://iot.pinoo.io)'ya aktivasyonda kullandığın e-postayla giriş yap. Giriş bilgileri e-postana gönderilir. **Varlıklar > Cihazlar** sayfasında kartının **Durum** sütununda **Aktif** yazmalı.

### Işık ne anlatıyor?

PinooMoto\_ThingsBoard\_Client yüklüyken Pinoo Moto'nun RGB ışığı ESP-01'in durumunu gösterir:

| Işık | Anlamı |
|---|---|
| **Turuncu** | ESP-01 Wi-Fi kurulum modunda. Telefonla `Pinoo_Moto_IoT_XXXX` ağına bağlanıp Wi-Fi'ı ayarla. |
| **Yeşil yanıp söner** | iot.pinoo.io'ya bağlandı. |
| **Kırmızı yanıp söner** | Bağlantı kurulamadı ya da koptu. Wi-Fi'ı ve internet bağlantını kontrol et. |
| **Mor** | Kartta token yok. Aktivasyonu yap. |

### Sorun giderme

| Sorun | Ne yapmalı? |
|---|---|
| Listede **JDY-23** görünmüyor | Kartın açık olduğundan emin ol. Başka bir telefon ya da bilgisayar karta bağlıysa bağlantıyı kes. Tarayıcıda Chrome ya da Edge kullan. |
| "Kart seri numarasını göndermedi" | Karta PinooMoto\_ThingsBoard\_Client yüklü olmayabilir. 1. adımı yeniden yap. |
| "Bu kart başka bir hesaba bağlı" | Kart daha önce başka bir e-postayla aktive edilmiş. **Evet, bu hesaba taşı** dersen eski hesaptaki bağlantı ve eski token çalışmaz. |
| "Bu e-posta başka bir karta bağlı" | Her e-posta tek bir karta bağlanır. Başka bir e-posta adresi dene. |
| Panelde cihaz **Pasif** görünüyor | ESP-01'in takılı olduğunu, ESP01\_ThingsBoard\_Firmware'in güncel olduğunu ve Wi-Fi'ın kurulduğunu kontrol et. Işığın rengine bak. |

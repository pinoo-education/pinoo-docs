# Hava Kararırsa Lambayı Yak! IFTTT Nedir?

![](../assets/image-20.png){ loading=lazy }

## IFTTT Nedir?

### “Eğer Bu Olursa → Şunu Yap” Sistemi

#### IFTTT açılımı:

**"If This Then That"** yani Türkçesiyle:<br>
&#xNAN;**“Eğer Bu Olursa, Şunu Yap”**

Bu, bir otomasyon sistemidir.<br>
Yani bir şey olduğunda, başka bir şeyi **sen uğraşmadan** yapar.

***

### IFTTT Ne İşe Yarar?

Günlük hayatta yaptığın bazı şeyleri **senin yerine otomatik yapar.**<br>
Üstelik farklı uygulamaları birbiriyle **bağlantıya sokar.**

#### Örnekler:

* **“Hava yağmurluysa → Telefonuma bildirim gönder”**
* **“Instagram’da fotoğraf paylaşınca → Otomatik olarak Google Drive’a yedekle”**
* **“Saat 22:00 olunca → Işığı kapat, telefonumun sesi kısılsın”**

Senin yapacağın işleri, **önceden belirlenmiş kurallar** ile otomatikleştirir.

***

### IFTTT Nerelerde Kullanılır?

| Alan                           | Örnek                                                            |
| ------------------------------ | ---------------------------------------------------------------- |
| **Akıllı Ev**                  | Hareket algılanınca ışıklar yansın                               |
| **Güvenlik**                   | Kapı açıldığında e-posta gönderilsin                             |
| **Sosyal Medya**               | Tweet atınca aynı içerik Instagram’a da yüklensin                |
| **Tarım**                      | Toprak kuruyunca otomatik sulama başlasın                        |
| **IoT (Nesnelerin İnterneti)** | Pinoo ESP32 sensör veri gönderdiğinde belirli bir işlem yapılsın |

***

## Peki IFTTT Nasıl Çalışır?

### Applet Nedir?

IFTTT’te yaptığın otomasyonlara **"applet"** denir.<br>
Yani her "eğer şu olursa → bunu yap" kuralı bir **mini programdır.**

Bir applet şu iki bölümden oluşur:

#### 1. If This (Eğer Bu):

Bir **tetikleyici olay** olur<br>
Örnek: Sıcaklık sensörü 30°C üstüne çıktı

![](../assets/image-89.png){ loading=lazy }

#### 2. Then That (O zaman Bunu Yap):

Bu olay gerçekleşince yapılacak **eylem**<br>
Örnek: Telefonuma “Hava sıcak!” bildirimi gelsin

![](../assets/image-90.png){ loading=lazy }

***

## Pinoo Kartı ile IFTTT Kullanımı

### Pinoo ESP32 Nasıl Dahil Edilir?

Pinoo kartın, sensörlerden veri alır ve bu verileri **IFTTT’ye iletebilir.**<br>
Bu sayede IFTTT senin kartına komut da gönderebilir.

#### Pinoo + IFTTT ile Neler Yapabilirsin?

| Proje                | Açıklama                                  |
| -------------------- | ----------------------------------------- |
| **Akıllı Lamba**     | IFTTT'ten gelen sinyalle lambayı aç/kapat |
| **Güvenlik Sistemi** | Kapı açıldığında e-posta gönder           |
| **Hava Takibi**      | Nem seviyesi düşünce bildirim gönder      |
| **Hırsız Alarmı**    | Hareket algılanınca telefon çalsın        |

***

### IFTTT Pro Üyeliği Neden Gerekli?

Ücretsiz sürümde sadece sınırlı sayıda applet oluşturabilirsin.<br>
Ancak **Pinoo gibi özel cihazlarla** çalışmak,<br>
ve **Webhooks** (kendi bağlantı noktaları) kullanmak için<br>
**IFTTT Pro üyeliği gerekir.**

Pro ile:

* Kendi API isteklerini atabilirsin
* Sensör verisi gönderip alabilirsin
* Daha fazla otomasyon oluşturabilirsin

***

## IFTTT ile Neler Kazanırsın?

Otomasyon → işleri unutmazsın, sistem senin yerine yapar<br>
Zaman kazancı → manuel kontrol gerekmez<br>
Entegrasyon → cihazlar birbiriyle konuşur<br>
Uzaktan kontrol → dünyanın neresinde olsan da cihazları yönetebilirsin

Örnek projelere aşağıdan ulaşabilirsin.

- :material-arrow-right-circle: ['Hey Google, Lambayı Aç' Diyelim! Google Asistan ile Pinoo'yu Kontrol Etmek](hey-google-lambayi-ac-diyelim-google-asistan-ile-pinooyu-kontrol-etmek.md)

- :material-arrow-right-circle: [Pinoo'dan Telefona Mesaj Gönderelim!](pinoodan-telefona-mesaj-gonderelim.md)

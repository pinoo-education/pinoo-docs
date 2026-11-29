---
icon: material/cloud-outline
---

# iot.pinoo.io Nedir?

### iot.pinoo.io Nedir?

![](../assets/ekran-goruntusu-2025-01-18-201441.png){ loading=lazy }

#### iot.pinoo.io Nedir?

**Haydi Baştan Alalım…**

Diyelim ki evde bir **Pinoo ESP32** kartın var.<br>
Buna **ısı, nem, ışık ya da hareket sensörü** taktın.<br>
Bu sensörler çalışıyor ama…<br>
&#xNAN;**"Veriyi nasıl göreceksin?"**<br>
&#xNAN;**"Bir olay olduğunda nasıl haberdar olacaksın?"**

İşte burada devreye **iot.pinoo.io** giriyor!

Bu site sayesinde:

* Kartının **canlı verilerini görebilir**,
* **Kurallar koyabilir**,
* **Uyarılar alabilir**,
* Ve her şeyi **tek bir panelden** kontrol edebilirsin.

***

![](../assets/image-74.png){ loading=lazy }

**1. Gösterge Paneli (Dashboard)**

> Burası senin **kontrol odan** gibi.

Burada kartından gelen:

* **Sıcaklık**,
* **Nem**,
* **Işık**,
* **Hareket**,
* ve daha birçok veriyi **grafiklerle** görebilirsin.

Mesela:

* Ortamın sıcaklığı 30 derece oldu → Panelde kırmızı bir uyarı yanar.
* Işık sensörü karanlık algıladı → “Ortama ışık gerekebilir” yazısı çıkar.

Her şeyi **canlı olarak**, **renkli kutucuklar ve göstergelerle** takip edersin.

***

![](../assets/image-75.png){ loading=lazy }

**2. Alarmlar Sekmesi**

> Burası “kart bir şey fark ederse beni uyar” dediğin yer.

Sen kuralları koyarsın:

* **"Nem %20'nin altına düşerse beni uyar"**,
* **"Hareket algılanırsa kırmızı ışık yaksın"**,
* **"Sıcaklık 35° olursa e-posta gönderilsin"** gibi.

Alarm çalıştığında:

* Panelde bildirim çıkar,
* E-posta alabilirsin,
* Hatta kartın bir işlem başlatabilir.

Yani sistem **senin yerine düşünüp tepki verir**.

***

![](../assets/image-76.png){ loading=lazy }

**3. Cihazlar Sekmesi**

> Burası senin Pinoo kartlarının listesi.

Birden fazla kartın varsa, hepsi burada görünür.

* Her birine bir **isim verebilirsin** (“Salon Sensörü”, “Balkon Kartı” gibi)
* Bağlantı durumunu görebilirsin (Çevrim içi mi, kopmuş mu?)
* Hangi sensörler takılı, neleri ölçüyor? Hepsi burada listelenir.

Yeni cihaz eklemek için:

* Cihazlar sekmesine git
* “Yeni Cihaz Ekle” de
* İsim ver, bağlantı bilgilerini gir<br>
  Ve hazır!

***

![](../assets/image-77.png){ loading=lazy }

**4. Rule Chains (Kurallar Zinciri)**

> Bu bölüm işin **arka plan beyni**.

Burada **akıllı kurallar zinciri** kurarsın.

Mesela şöyle bir mantık kurabilirsin:

1. Nem sensörü %20 altına düştü mü?
2. Evet → Alarm üret
3. Aynı zamanda → Cihazdaki pompayı çalıştır
4. Sonra → Alarmı gösterge paneline gönder
5. Ve → E-posta at

Bu kuralları **sürükle-bırak yöntemiyle** oluşturursun.<br>
Kod yazmana gerek yok!<br>
Her adımı kutucuklar hâlinde görebilirsin.<br>
Bir nevi **akıllı otomasyon sistemi** kuruyorsun.

***

**Hepsi Nasıl Birleşiyor?**

1. **Pinoo kartın** veriyi ölçüyor.
2. Bu veriler **iot.pinoo.io**'ya gönderiliyor.
3. **Gösterge Paneli** sana anlık olarak her şeyi gösteriyor.
4. **Alarmlar**, belirlediğin durumlarda seni uyarıyor.
5. **Cihazlar sekmesinden** hangi cihaz ne durumda görebiliyorsun.
6. **Rule Chains** sayesinde her şeyi otomatikleştiriyorsun.

***

**Örnek Uygulama Senaryosu**

> Diyelim ki bir serada çalışıyorsun.<br>
> Toprakta bir **nem sensörü**,<br>
> Seranın içinde bir **sıcaklık sensörü** var.

Kurduğun sistem şunu yapıyor:

* Nem %25 altına düştüğünde → Alarm → Pompa açılıyor
* Sıcaklık 35 derece olunca → Alarm → Fan devreye giriyor
* Tüm bunlar panelde gösteriliyor
* Aynı anda sana bildirim geliyor

Ve sen bu sistemi sadece **iot.pinoo.io’dan izliyorsun.**

***

**Sonuç**

**iot.pinoo.io**, Pinoo kartını **internete bağlaman**,<br>
**veri toplaman**,<br>
**otomasyon kurman** ve<br>
**her şeyi tek yerden yönetmen** için tasarlanmış süper bir kontrol merkezidir.

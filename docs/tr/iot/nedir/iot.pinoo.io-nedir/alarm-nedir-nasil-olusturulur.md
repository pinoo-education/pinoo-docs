# Alarm Nedir? Nasıl Oluşturulur?

## Alarm Nedir?

Alarm, bir cihaz, varlık veya sistemde meydana gelen anormal durumları ya da belirli koşulları tanımlayan bir uyarıdır. Alarmlar, izleme ve gözlemleme süreçlerini otomatikleştirerek sorunların erken tespit edilmesini ve hızlı müdahale edilmesini sağlar. Belirli eşik değerleri aşıldığında veya belirlenmiş koşullar gerçekleştiğinde, alarmlar oluşturabilir ve kullanıcılara bildirimde bulunabilir.

### **Peki nasıl oluşturulur?**

- :material-arrow-right-circle: [Rule Chain Nedir? Nasıl Oluşturulur?](rule-chain-nedir-nasil-olusturulur.md)

Rule Chain oluşturma dökümanımızda rule chain oluşturmaya değinmiştik. Öncelikle bir rule chain oluşturmuş olmanız gerekmektedir.

Rule chain oluşturduktan sonra,

Rule chain nesnemize girelim.

![](../../assets/image-98.png){ loading=lazy }

Öncelikle ekranımıza bir **script** yani kod nesnesi sürükleyelim.

Resimdeki gibi bir ekran karşımıza çıkacak.

Biz bu örnekte [SMS Gönderme](../../../esp32/iot-projeleri/pinoodan-telefona-mesaj-gonderelim.md) dökümanımızda kullandığımız kodu kullanacağız.

Ayrıntılı bilgiye ilgili dökümandan ulaşabilirsiniz.

![](../../assets/image-100.png){ loading=lazy }

Biz resimdeki gibi Script nesnesini doldurduk.

Burada **return** ifadesi kodun yanıt olarak vereceği bilgiyi temsil ederken,

**msg** nesnesi bağlı cihazlarımızdaki değişkenlere (örnek dökümanlarımızda isikSiddeti, hareketVar değişkenlerini kullandık) erişebilmemizi sağlamaktadır.

_**msg.hareketVar**_ ile hareketin algılanması durumunda saklanan değere erişmekte olup, **== true** ifadesi ile gelen yanıtın olumlu bir yanıt yani hareketin gerçekten algılandığını tespit ediyoruz.

**;** ile kodumuzun bittiğini Script nesnesine söylüyoruz.

Add butonuna basarak script nesnesini oluşturalım.

![](../../assets/image-99.png){ loading=lazy }
![](../../assets/image-101.png){ loading=lazy }
Şekildeki gibi bir görüntü elde etmeliyiz.

Şimdi input nesnesini script nesnesi ile resimdeki gibi bağlayalım.

Input nesnesi, cihazlardan gelen verileri işlemektedir.
![](../../assets/20250713-1314-28-9296582-ezgif-com-video-to-gif-converter.gif){ loading=lazy }
Şimdi alarm oluşturmamız için gereken nesnemizi bulalım.
![](../../assets/image-102.png){ loading=lazy }
Arama kutucuğunda "alarm" araması yaptıktan sonra, "create alarm" nesnesini sürükleyelim.

![](../../assets/image-103.png)

Şu şekilde bir ekran bizi karşılayacak.

Buradan nesnemize bir ad verelim. "Hareket Alarmı" uygun olacaktır.

![](../../assets/image-104.png)

Aşağı kaydırdığımızda **"Alarm type"** kısmı gözükecek **alarmın adını**, **"Alarm severity"** ise **alarmın önem seviyesini** belirtir.

Alarmların önem seviyesi sırasıyla Kritik, Birincil, İkincil, Uyarı, Belirsiz şeklindedir.
![](../../assets/image-105.png){ loading=lazy }
![](../../assets/image-106.png){ loading=lazy }

Alarmımızın adını Hareket Algılandı olarak belirledik.

Add tuşuna basarak nesnemizi ekleyelim.

Eklediğimiz alarm nesnesini aşağıda gösterildiği gibi script nesnemize bağlayalım.

![](../../assets/20250713-1402-14-9823945-ezgif-com-video-to-gif-converter.gif){ loading=lazy }

Rule chain'i kaydetmek için sağ alttaki tik işaretine basın.

Böylece alarmı oluşturacak sistemi kurmuş olduk.

Alarm oluşması durumunda Alarms sayfasından alarmlarınızı görüntüleyebilirsiniz.

![](../../assets/image-107.png){ loading=lazy }

Ayrıca oluşan alarmlar size bildirim olarak da düşmektedir.

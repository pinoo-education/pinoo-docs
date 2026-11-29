# Pinoo Moto Nedir?
![](../assets/pinoo-moto-etiketli-1.png){ width="563" loading=lazy }
## Pinoo Moto Nedir?

Pinoo Moto; eğitim, prototipleme ve robotik projeler için tasarlanmış, çoklu motor kontrolünü tek merkezden sağlayan gelişmiş bir motor kontrol kartıdır.

Arduino Uno ile aynı mikrodenetleyiciyi kullandığı için Arduino ekosistemiyle tamamen uyumludur.

### Ne işe yarar?

Pinoo Moto ile şunları yapabilirsin:

* Çoklu Motor Sürme: Aynı anda 8 adet DC motoru veya 4 adet step motoru bağımsız olarak kontrol edebilirsin. Servo motorları da aynı sürücüden (16 kanala kadar) sürebilirsin. Hangi motorun hangi kanalda olduğunu [Motor Kanal Haritası](../../moto/motorlarin-kullanimi/motor-kanal-haritasi.md) sayfasında bulabilirsin.
* Farklı Voltaj Yönetimi: VM1 ve VM2 hatları sayesinde, farklı gerilimle çalışan motorları aynı anda güvenle besleyebilirsin.
* Kablosuz Kontrol: Üzerindeki yerleşik Bluetooth çipi (JDY-23) veya harici Wi-Fi modülü (ESP-01) girişiyle projelerini uzaktan yönetebilirsin.
* Kolay Modül Bağlantısı: Pinoo sensör ve modüllerini RJ11 portları sayesinde kablo karmaşası yaşamadan tak-çalıştır şeklinde bağlayabilirsin.

### Önemli Bileşenleri ve Terimler

* TB6612: Kart üzerinde 4 adet bulunan, motorları yüksek verimlilikle süren sürücü entegresidir.
* PCA9685: Kartın 16 kanallı motor sürücüsüdür. DC motor, step motor ve servo kanallarını üretir.
* RJ11 Portu: Pinoo modüllerini hızlıca bağlamanı sağlayan 4 adet numaralandırılmış kapıdır.
* NeoPixel RGB LED: Durum göstergeleri veya görsel efektler için kullanabileceğin 2 adet adreslenebilir kırmızı, yeşil ve maviden oluşan LED'dir.
* Pasif Buzzer: Sesli uyarılar ve melodiler üretmeni sağlayan dahili ses bileşenidir.
* Type-C: Kartı modern ve pratik bir şekilde enerjilendirmeni ve kod yüklemeni sağlayan girişidir.

#### Basit mantık şöyledir:

* Gücü ve motorları bağlarsın.
* Pinoo modülleri veya sensörlerle etkileşim kurarsın.
* Yazdığın kodla çoklu motor sistemini tek bir karttan yönetirsin.

#### Nasıl Kullanılır?

1. Motorlarını ve ihtiyacın olan Pinoo modüllerini karta bağla.
2. Type-C veya harici güç kaynağı ile karta enerji ver.
3. Arduino IDE veya uyumlu kodlama editörünü aç.
4. Kodunu yazıp kartına yükle.
5. Bluetooth veya kablolu bağlantı ile robotunu harekete geçir.

**Sonraki adım:** [Pinoo Moto Kart Şeması](../../moto/nedir/pinoo-moto-kart-semasi.md)

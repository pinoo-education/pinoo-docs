---
icon: material/web
---

# IoT (Nesnelerin İnterneti) Nedir?

### IoT kısaca nedir?

IoT, cihazların internete bağlanıp veri göndermesi ve veri almasıdır.

Bu yüzden adına **Nesnelerin İnterneti** denir. Yani sadece bilgisayarlar değil, sensörler ve cihazlar da internete bağlanır.

![](../assets/image-2.png){ loading=lazy }

### Ne işe yarar?

IoT sayesinde cihazlar:

* Ölçüm yapar
* Veriyi internete yollar
* Uzaktan izlenir
* Belirli kurallara göre otomatik tepki verir

Örnek:

* Toprak kuruduysa sulama başlar
* Oda çok ısındıysa uyarı gelir
* Hareket algılandıysa bildirim çıkar

### Karıştırılabilecek terimler

* **Sensör** — Ortamdan bilgi toplayan parçadır.
* **Veri** — Ölçülen bilgidir. Sıcaklık, nem, ışık gibi.
* **Bulut** — Verilerin internet üzerindeki sistemlerde tutulmasıdır.
* **Telemetri** — Cihazdan internet üzerinden gelen ölçüm verisidir.
* **MQTT** — Cihazların hafif ve hızlı mesajlaşma yöntemidir.

### Nasıl çalışır?

Temel akış genelde şöyledir:

1. Sensör bir değeri ölçer.
2. Kart bu değeri okur.
3. Değer internete gönderilir.
4. Sen değeri panelden görürsün.

### Gerçek hayattan örnek

![](../assets/image-85.png){ loading=lazy }

Bir serada nem sensörü olduğunu düşün. Toprak kuruduğunda sistem bunu fark eder. Sonra veri internete gider ve gerekirse sulama başlar.

### Pinoo ile ilişkisi

Pinoo Pi, sensör verilerini toplar. Uygun kurulum yapıldığında bu veriler internet üzerinden izlenebilir.

Bu noktada [iot.pinoo.io Nedir?](what-is-iot-pinoo-io.md) sayfası devreye girer.


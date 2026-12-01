---
icon: material/information-outline
---

# Pinoo ESP32 Kartı Nedir?

![Pinoo ESP32 kartı (Shield V1.2)](../assets/pinoo-esp32-v1-2.png){ width="563" loading=lazy }

### **Pinoo ESP32 Kartı Nedir?**

**Pinoo ESP32**, sensörler, motorlar, ekranlar ve diğer modüllerle kolayca proje geliştirmeye olanak tanıyan bir geliştirme kartıdır. Temelinde Wi-Fi ve Bluetooth destekli **ESP32 mikrodenetleyici** bulunur. Bu kart, özellikle **kodlama eğitimleri, IoT projeleri** için uygundur.

***

### **Genel Özellikleri:**

* **ESP32 Mikrodenetleyici** (Wi-Fi + Bluetooth desteği ile)
* USB ile programlama (Arduino IDE, Pinoo Studio, vb.)
* 10 adet bağlantı kapısı (RJ11 tipi)
* 5V regülasyonu ve dahili güç yönetimi
* I2C desteği (LCD ekran vb. için)
* Sensör/modül tak-çalıştır desteği (renkli kapılar ile)

***

### **Kapılar**

Kartta **10 kapı** bulunur. Kapılar dijital, analog ve I2C olarak farklı türdedir:

* **Kapı 1 – 4:** Dijital (LED, buton, hareket sensörü gibi modüller). Ultrasonik gibi iki sinyalli modüller Kapı 3, 4, 6, 7 ya da 8'e takılır.
* **Kapı 5 ve 9:** Yalnızca okuma yapan kapılar (buton, ışık sensörü, potansiyometre gibi modüller).
* **Kapı 6 – 8:** Hem dijital hem analog.
* **Kapı 10:** I2C (LCD ekran).

Hangi kapının hangi pine bağlı olduğunu ve hangi modülün nereye takılacağını [Pinoo ESP32 Kart Şeması](board-map.md) sayfasında bulabilirsin.


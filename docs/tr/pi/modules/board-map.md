---
icon: material/map-outline
---

# Pinoo Pi Kart Şeması

### Pinoo Pi kart şeması ne işe yarar?

Bu şema, hangi modülün hangi kapıya takılacağını hızlıca görmeni sağlar.

Bir projeye başlamadan önce şemaya bakman işini kolaylaştırır. Böylece yanlış porta takma ihtimalin azalır.

### Şemayı nasıl okursun?

* Kapı numaralarına bak.
* Renkleri kontrol et.
* Modülün sayfasındaki bağlantı bilgisini şemayla eşleştir.

### Karıştırılabilecek terimler

* **Analog kapı** — Değeri kademeli değişen modüller için kullanılır.
* **Dijital kapı** — Açık-kapalı gibi çalışan modüller için kullanılır.
* **Giriş/çıkış** — Kartın veri alması ya da veri göndermesidir.

!!! info "Bilgi"

    Bir modül çalışmıyorsa önce doğru kapıya takılı olup olmadığını kontrol et.

![](../assets/pinoo-pi-sema.png){ loading=lazy }

!!! note "Kapı 3'ün iki pini"
    Kapı 3 mor-yeşildir, yani iki sinyal pini vardır: **pin 2** (`PORT_3A`) ve **pin 3**. Pinoo Studio 3.4 iki pini de kullanır (örneğin mesafe sensöründe trig için 3, echo için 2). Kartın Arduino tanım dosyasında (`pins_arduino.h`) şimdilik yalnız `PORT_3A` tanımlı; ikinci pin için kodda doğrudan `3` yazılır.

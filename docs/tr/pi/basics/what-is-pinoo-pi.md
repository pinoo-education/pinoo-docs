---
icon: material/information-outline
---

# Pinoo Pi Nedir?

![](../assets/adsiz-tasarim-2.png){ loading=lazy }
 
![](../assets/pinoo-pi-kart-resmi-2-1.png){ loading=lazy }

### Pinoo Pi kısaca nedir?

Pinoo Pi, projeleri daha kolay kurman için hazırlanmış bir geliştirme kartıdır.

Raspberry Pi ile birlikte çalışır. Sensör, motor ve modülleri daha düzenli bağlamanı sağlar.

İstersen Raspberry Pi ile kullanırsın. İstersen kartın üzerindeki denetleyici ile tek başına çalıştırırsın.

### Pinoo Pi ne işe yarar?

Pinoo Pi ile şunları daha rahat yaparsın:

* Sensör bağlama
* Motor çalıştırma
* Kodlama projeleri geliştirme

Kısacası kart, kablo karmaşasını azaltır. Projeyi kurmayı hızlandırır.

### Kartın üzerinde neler var?

* **Giriş kapıları** — Modülleri kolay bağlamak içindir.
* **Motor girişleri** — DC motor ve step motor bağlamak içindir.
* **DC güç girişi** — Karta dışarıdan güç vermek içindir.
* **GPIO uyumu** — Raspberry Pi ile haberleşmeyi sağlar.
* **RP2040 mikrodenetleyicisi** — Kartın komutları işlemesini sağlar.

### Karıştırılabilecek terimler

* **Raspberry Pi** — Küçük bir bilgisayardır.
* **Mikrodenetleyici** — Küçük ama hızlı çalışan bir kontrol birimidir.
* **GPIO** — Kartların birbirine sinyal taşıdığı pinlerdir.
* **Analog** — Değer yavaş yavaş değişir. Örneğin ışık seviyesi.
* **Dijital** — Genelde iki durum vardır. Açık-kapalı gibi.
* **DC güç** — Doğru akımdır. Adaptör ya da pil gibi kaynaklardan gelir.

### Kapılar nasıl ayrılır?

* **1 ve 2 numaralı kapılar** analog modüller içindir.
* **3, 4, 5, 6, 7 ve 8 numaralı kapılar** dijital modüller içindir.
* **Motor girişleri** hareketli projeler içindir.

!!! info "Bilgi"

    Bir modülü takmadan önce sayfadaki kapı bilgisini kontrol et. Yanlış kapı seçimi modülün çalışmamasına neden olabilir.

### Nasıl kullanılır?

En yaygın kullanım sırası şöyledir:

1. Raspberry Pi üzerine Pinoo Pi kartını tak.
2. Uygun güç bağlantısını yap.
3. Modülünü doğru kapıya bağla.
4. Pinoo Studio veya Arduino IDE ile kodunu çalıştır.

### Güç verirken dikkat et

Pinoo Pi için genelde **9V ile 12V arası DC adaptör** kullanılır. Motor kullanıyorsan güçlü ve güvenilir bir adaptör seçmelisin.

Bağlantıyı yapmadan önce kabloları kontrol et. Özellikle güç girişinde acele etme.

### Sonraki adım

Devam etmeden önce şu sayfalar işini kolaylaştırır:

* [Raspberry Pi Nedir?](what-is-raspberry-pi.md)
* [Pinoo Studio Nedir?](pinoo-studio.md)
* [Pinoo Pi Kart Şeması](../modules/board-map.md)


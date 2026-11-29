# Çizgi İzleme Sensörü Nedir? Nasıl Kullanılır?

Çizgi izleme sensörü, zeminde siyah bir çizgi olup olmadığını algılayan bir giriş modülüdür. Üzerinde sol ve sağ olmak üzere iki sensör bulunur. Bu iki sensör sayesinde robotun çizginin sağında mı, solunda mı yoksa tam üzerinde mi olduğunu anlayabilirsin. Çizgi izleyen robot arabalar bu modülle yapılır.

!!! info "Bilgi"

    **Takılabileceği kapı:** Kapı 3 (kırmızı-sarı). Bu modül **analog** çalışır, iki analog girişi olan bir kapı ister. Kapıların haritasını [Pinoo Moto Kart Şeması](../../moto/nedir/pinoo-moto-kart-semasi.md) sayfasında görebilirsin.

![Çizgi izleme sensörü, Pinoo modül tablosunda öne çıkarılmış](../assets/moto-modul-cizgi-izleme-sensoru.jpg)

***

## 1. Nasıl Çalışır?

Her sensör zemine kızılötesi ışık gönderir ve yansıyan ışığı ölçer. Beyaz zemin ışığı çok yansıtır, siyah çizgi ise az yansıtır. Sensör bu farkı **0 ile 1023 arasında bir sayı** olarak verir. Sayının beyazda mı siyahta mı büyük olduğu zemine ve sensörün yüksekliğine göre değişebilir, bu yüzden ilk kullanımda değerlere bakıp bir **eşik** seçersin. Eşiğin üstündeki değer "çizgi var" sayılır.

| Sol sensör | Sağ sensör | Anlamı                                  |
| ---------- | ---------- | --------------------------------------- |
| Çizgi var  | Çizgi var  | Robot çizginin üstünde (ya da kavşakta) |
| Çizgi var  | Çizgi yok  | Çizgi solda, sola dönmen gerekir        |
| Çizgi yok  | Çizgi var  | Çizgi sağda, sağa dönmen gerekir        |
| Çizgi yok  | Çizgi yok  | Çizgi kaybedildi                        |

***

## 2. Bağlantı ve Pin Yapısı

Modül iki analog sinyal verdiği için Pinoo Moto'da **Kapı 3**'e takılır. Kapı 3'ün iki pini de yalnızca analog giriştir, tam bu modüle uygundur.

| Kart Modeli    | Kullanılabilecek Kapılar (Doors)           |
| -------------- | ------------------------------------------ |
| **Pinoo Moto** | Kapı 3 (Kapı 4 de kabul edilir, önerilmez) |

| Sensör     | Kapının pini |
| ---------- | ------------ |
| Sol sensör | pin4 (A6)    |
| Sağ sensör | pin2 (A7)    |

!!! warning "Dikkat"

    Kapı 1 ve Kapı 2 dijital kapılardır, bu modül oraya takılırsa derleme hatası (`E04`) alırsın. Kapı 4 analog okuyabilir ama motor sürücüyle ortak I2C hattıdır. Çizgi izleyen arabada motor kullanacağın için modülü Kapı 4'e değil, Kapı 3'e tak.

### Bağlantı Diyagramı

```mermaid
graph LR
    PinooCard["Pinoo Moto Kartı"] -->|"Kapı 3 (Kırmızı-Sarı)"| RJ11_Kablo["RJ11 Bağlantı Kablosu"]
    RJ11_Kablo --> Modul["Çizgi İzleme Sensörü"]
```

***

## 3. Pinoo SDK ile Kullanım (Arduino C++)

Aşağıdaki kod Kapı 3'e bağlı çizgi izleme sensörünün sol ve sağ değerlerini seri monitöre yazar ve eşiğe göre çizgi olup olmadığını gösterir.

```cpp
/**
 * @file LineTracker.ino
 * @brief Bilingual (TR/EN) example for Pinoo Line Tracker module.
 * 
 * Bu örnek Door 3'a bağlı Çizgi İzleme Sensörü modülünün kullanımını gösterir.
 * Modül ANALOG çalışır: sol ve sağ sensör 0-1023 arası değer verir. Bu yüzden iki analog
 * girişi olan bir kapıya (Joystick'in bağlandığı kapı) takılır. Değerler zemine ve sensör
 * yüksekliğine göre değişir: önce Seri Monitör'den kendi zemindeki değerlere bak, sonra
 * setThreshold() ile eşiği ayarla. Eşiğin üstündeki değer "çizgi var" sayılır.
 * 
 * This example demonstrates usage of the Line Tracker module connected to Door 3.
 * The module is ANALOG: the left and right sensors return a value between 0 and 1023.
 * It therefore connects to a door with two analog inputs (the same door type as the Joystick).
 * Values depend on the surface and sensor height: check the Serial Monitor on your own surface
 * first, then tune setThreshold(). A reading above the threshold counts as "line detected".
 */

#include <Pinoo.h>

// Door 3'a bağlı Çizgi İzleme Sensörü / Line Tracker connected to Door 3 (two analog inputs)
Pinoo_LineTracker tracker(DOOR3);

void setup() {
  Serial.begin(9600);
  tracker.begin(); // Sensörü başlat / Initialize tracker

  // Çizgi eşiği (0-1023, varsayılan 512) / Line threshold (0-1023, default 512)
  tracker.setThreshold(512);
}

void loop() {
  // Sol ve sağ sensör değerlerini oku / Read left and right sensor values
  int leftValue = tracker.readLeft();
  int rightValue = tracker.readRight();

  Serial.print("Sol / Left: ");
  Serial.print(leftValue);
  Serial.print(tracker.isOnLineLeft() ? " (SIYAH / BLACK)" : " (BEYAZ / WHITE)");
  Serial.print(" | Sag / Right: ");
  Serial.print(rightValue);
  Serial.println(tracker.isOnLineRight() ? " (SIYAH / BLACK)" : " (BEYAZ / WHITE)");

  delay(200);
}
```

Bu kodu Arduino IDE'de **Dosya > Örnekler > Pinoo Modules > Pinoo\_Moto > LineTracker** yolundan açabilirsin.

### Ne göreceksin?

Seri monitörü 9600 baud ile aç. Sensörün altına önce beyaz kâğıt, sonra siyah bant koy ve iki sensörün sayılarına bak. Sayılar belirgin şekilde değişir. Beyaz ile siyahın değerlerinin ortasında bir sayı seç ve `tracker.setThreshold(...)` içine yaz. Bundan sonra satırlar `BEYAZ` ile `SIYAH` arasında değişir.

***

## 4. Kullanılan Fonksiyonlar

| Fonksiyon            | Ne yapar?                                                     |
| -------------------- | ------------------------------------------------------------- |
| `begin()`            | Sensör pinlerini hazırlar. `setup()` içinde bir kez çağrılır. |
| `readLeft()`         | Sol sensörün analog değerini verir (0–1023).                  |
| `readRight()`        | Sağ sensörün analog değerini verir (0–1023).                  |
| `setThreshold(eşik)` | Çizgi için eşik değerini ayarlar (0–1023, varsayılan 512).    |
| `isOnLineLeft()`     | Sol değer eşiğin üstündeyse `true` döner.                     |
| `isOnLineRight()`    | Sağ değer eşiğin üstündeyse `true` döner.                     |

***

## 5. Sık Yapılan Hatalar

| Belirti                            | Olası neden                                           | Çözüm                                                     |
| ---------------------------------- | ----------------------------------------------------- | --------------------------------------------------------- |
| Derleme hatası `E04`               | Modül iki analog girişi olmayan bir kapıya tanımlandı | `DOOR3` kullan                                            |
| Değerler hep aynı                  | Modül Kapı 1 ya da 2'ye takılı (dijital kapılar)      | Kapı 3'e tak, koddaki `DOOR3` ifadesini de kontrol et     |
| `SIYAH` / `BEYAZ` hep aynı çıkıyor | Eşik zeminine uygun değil                             | Seri monitördeki değerlere bak, `setThreshold` ile ayarla |
| Değerler karışık geliyor           | Zemin ile sensör arası çok uzak                       | Sensörü zemine yaklaştır                                  |

Daha fazla çözüm için [Sorun Giderme](../../moto/sorun-giderme.md) sayfasına bak.

***

## Sonraki Adım

Çizgi izleme sensörünü DC motorlarla birleştirerek çizgi izleyen bir araba yapabilirsin. DC motorları sürmek için [Motor Kanal Haritası](../../moto/motorlarin-kullanimi/motor-kanal-haritasi.md) sayfasına bak.

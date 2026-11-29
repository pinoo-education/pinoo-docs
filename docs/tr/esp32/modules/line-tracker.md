---
icon: material/vector-polyline
---

# Çizgi İzleme Sensörü Nedir? Nasıl Kullanılır?

Çizgi izleme sensörü, zeminde siyah bir çizgi olup olmadığını algılayan bir giriş modülüdür. Üzerinde sol ve sağ olmak üzere iki sensör bulunur. Bu iki sensör sayesinde robotun çizginin sağında mı, solunda mı yoksa tam üstünde mi olduğunu anlayabilirsin. Çizgi izleyen robot arabalar bu modülle yapılır.

!!! info "Bilgi"

    **Takılabileceği kapılar:** Kapı 5, 6, 7, 8, 9 (iki analog). Kapıların haritasını [Pinoo ESP32 Kart Şeması](../basics/board-map.md) sayfasında görebilirsin.

![Çizgi İzleme Sensörü, Pinoo modül tablosunda öne çıkarılmış](../assets/modul-cizgi-izleme-sensoru.jpg)

***

## 1. Nasıl Çalışır?
Her sensör zemine kızılötesi ışık gönderir ve yansıyan ışığı ölçer. Beyaz zemin ışığı çok yansıtır, siyah çizgi ise az yansıtır. Sensör bu farkı **0 ile 1023 arasında bir sayı** olarak verir. Sayının beyazda mı siyahta mı büyük olduğu zemine ve sensörün yüksekliğine göre değişebilir, bu yüzden ilk kullanımda değerlere bakıp bir **eşik** seçersin. Eşiğin üstündeki değer "çizgi var" sayılır.

| Sol sensör | Sağ sensör | Anlamı |
| --- | --- | --- |
| Çizgi var | Çizgi var | Robot çizginin üstünde (ya da kavşakta) |
| Çizgi var | Çizgi yok | Çizgi solda, sola dönmen gerekir |
| Çizgi yok | Çizgi var | Çizgi sağda, sağa dönmen gerekir |
| Çizgi yok | Çizgi yok | Çizgi kaybedildi |

***

## 2. Bağlantı ve Pin Yapısı

Bu modül Pinoo ESP32 üzerinde uygun özelliklere sahip bir kapıya (door) bağlanmalıdır.

| Kart Modeli | Kullanılabilecek Kapılar (Doors) |
| --- | --- |
| **Pinoo ESP32** | Kapı 5, 6, 7, 8, 9 |

!!! warning "Dikkat"

    Bu modül iki analog sinyal kullanır (kapının pin4'ü ve pin2'si). Wi-Fi açıkken **Kapı 6 ve Kapı 7**'den analog okuma yapılamaz (ADC2). İnternete bağlı projelerde **Kapı 5, 8 ya da 9**'u kullan.

### Bağlantı Diyagramı

```mermaid
graph LR
    PinooCard["Pinoo ESP32 Kartı"] -->|"Analog kapı (5, 6, 7, 8, 9)"| RJ11_Kablo["RJ11 Bağlantı Kablosu"]
    RJ11_Kablo --> Modul["Çizgi İzleme Sensörü"]
```

***

## 3. Pinoo SDK ile Kullanım (Arduino C++)

Aşağıdaki kod, bu modülün **Pinoo SDK** kullanılarak hazırlanmış örneğidir. Örnekte modül **Kapı 8**'e bağlanmıştır. Arduino IDE'de **Dosya > Örnekler > Pinoo Modules > Pinoo\_ESP32 > LineTracker** yolundan da açabilirsin.

```cpp
/**
 * @file LineTracker.ino
 * @brief Pinoo ESP32 Shield — Çizgi İzleme modülü kullanım örneği.
 *
 * Bu örnek Port 8'e bağlı olan kızılötesi Çizgi İzleme (Line Tracker) sensörünün
 * siyah/beyaz zemin değerlerini okumayı gösterir.
 *
 * UYARI: Çizgi İzleme modülü ANALOGDUR (sol ve sağ sensör 0-1023 değer verir), bu yüzden
 * iki analog girişi olan bir porta (Joystick'in bağlandığı port) takılmalıdır.
 *
 * Bilingual (TR/EN) Line Tracker sensor example for Pinoo ESP32 Shield.
 */

#include <Pinoo.h>

#if !defined(ARDUINO_ARCH_ESP32)
  #error "Bu ornek yalnizca Pinoo ESP32 Shield icin gecerlidir. / This example is only for Pinoo ESP32 Shield."
#endif

// Port 8 üzerinde Çizgi İzleme Sensörü / Line Tracker on Port 8 (two analog inputs, ADC1: Wi-Fi ile birlikte çalışır)
Pinoo_LineTracker tracker(DOOR8);

void setup() {
  Serial.begin(115200);
  tracker.begin(); // Sensörü başlat / Initialize line tracker
  tracker.setThreshold(512); // Çizgi eşiği (0-1023) / Line threshold (0-1023)
}

void loop() {
  // Sol ve sağ sensörlerin çizgi algılama durumlarını oku
  // Read left and right sensor detection states (black vs white)
  Serial.print("Sol Sensör / Left: ");
  Serial.print(tracker.readLeft());
  Serial.print(tracker.isOnLineLeft() ? " (SIYAH / BLACK)" : " (BEYAZ / WHITE)");
  Serial.print(" | Sağ Sensör / Right: ");
  Serial.print(tracker.readRight());
  Serial.println(tracker.isOnLineRight() ? " (SIYAH / BLACK)" : " (BEYAZ / WHITE)");

  delay(200);
}
```

### Ne göreceksin?

Seri monitörü 115200 baud ile aç. Sensörün altına önce beyaz kâğıt, sonra siyah bant koy ve iki sensörün sayılarına bak. Beyaz ile siyahın değerlerinin ortasında bir sayı seç ve `tracker.setThreshold(...)` içine yaz. Bundan sonra satırlar `BEYAZ` ile `SIYAH` arasında değişir.

***

## 4. Kullanılan Fonksiyonlar

| Fonksiyon | Ne yapar? |
| --- | --- |
| `begin()` | Sensör pinlerini hazırlar. `setup()` içinde bir kez çağrılır. |
| `readLeft()` | Sol sensörün analog değerini verir (0–1023). |
| `readRight()` | Sağ sensörün analog değerini verir (0–1023). |
| `setThreshold(eşik)` | Çizgi için eşik değerini ayarlar (0–1023, varsayılan 512). |
| `isOnLineLeft()` | Sol değer eşiğin üstündeyse `true` döner. |
| `isOnLineRight()` | Sağ değer eşiğin üstündeyse `true` döner. |

***

## 5. Sık Yapılan Hatalar

| Belirti | Olası neden | Çözüm |
| --- | --- | --- |
| Derleme hatası `E04` | Modül iki analog girişli bir kapı istiyor | `DOOR5`, `DOOR8` ya da `DOOR9` kullan |
| Modül çalışmıyor | Kablo yanlış kapıya takılı ya da koddaki kapı farklı | Kabloyu ve koddaki `DOORn` ifadesini karşılaştır |
| `SIYAH` / `BEYAZ` hep aynı çıkıyor | Eşik zeminine uygun değil | Seri monitördeki değerlere bak, `setThreshold` ile ayarla |
| Değerler karışık geliyor | Zemin ile sensör arası çok uzak | Sensörü zemine yaklaştır |

***

## Sonraki Adım

Diğer modülleri keşfetmek için [Modüllerin Kullanımı](led.md) bölümüne, hangi modülün hangi kapıya takıldığını görmek için [Kart Şeması](../basics/board-map.md) sayfasına bak.


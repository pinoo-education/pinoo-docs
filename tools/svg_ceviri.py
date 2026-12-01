# Türkçe SVG şemaların İngilizce ve Fransızca kopyalarını üretir: docs/<dil>/<aynı yol>.
# tools/diller.py, docs/<dil> içindeki dosyaları Türkçenin üstüne yazdığı için Markdown'daki yollar değişmez.
#
# Kullanım (depo kökünden): python tools/svg_ceviri.py
import pathlib, re, html

KOK = pathlib.Path(__file__).resolve().parent.parent
SVGLER = [
    "esp32/quick-start/assets/baglanti-semasi.svg",
    "esp32/quick-start/assets/ide-dugmeleri.svg",
    "moto/assets/moto-kapi-ve-pin-haritasi-1.svg",
    "moto/assets/moto-modul-kapi-uyumu-1.svg",
    "moto/assets/moto-motor-kanal-haritasi.svg",
]

# Türkçe: (İngilizce, Fransızca). Burada olmayan metinler (kod adları, pin adları) olduğu gibi kalır.
C = {
    "Pinoo ESP32 kartını bilgisayara bağlama şeması": ("Connecting the Pinoo ESP32 board to the computer", "Brancher la carte Pinoo ESP32 à l'ordinateur"),
    "kodunu burada yazarsın": ("you write your code here", "tu écris ton code ici"),
    "Bilgisayar": ("Computer", "Ordinateur"),
    "micro-USB veri kablosu": ("micro-USB data cable", "câble de données micro-USB"),
    "ESP32'nin altındaki küçük girişe tak": ("plug into the small port under the ESP32", "branche-le dans la petite prise sous l'ESP32"),
    "Arduino IDE'nin üst çubuğundaki düğmeler": ("The buttons on the Arduino IDE top bar", "Les boutons de la barre du haut de l'Arduino IDE"),
    "Doğrula": ("Verify", "Vérifier"),
    "Kodunda hata var mı bakar": ("Checks your code for mistakes", "Vérifie s'il y a des erreurs"),
    "Yükle": ("Upload", "Téléverser"),
    "Kodu karta gönderir": ("Sends the code to the board", "Envoie le code à la carte"),
    "Kart ve port": ("Board and port", "Carte et port"),
    "Hangi kart, hangi kablo": ("Which board, which cable", "Quelle carte, quel câble"),
    "Seri Monitör: kartın mesajları": ("Serial Monitor: messages from the board", "Moniteur série : les messages de la carte"),
    "Pinoo Moto: Kapı ve Pin Haritası": ("Pinoo Moto: Port and Pin Map", "Pinoo Moto : carte des ports et des broches"),
    "Dört RJ11 kapısı ve dahili bileşenlerin bağlı olduğu pinler (ATmega328P)": ("The four RJ11 ports and the pins of the built-in parts (ATmega328P)", "Les quatre ports RJ11 et les broches des composants intégrés (ATmega328P)"),
    "Kapı 1": ("Port 1", "Port 1"), "Kapı 2": ("Port 2", "Port 2"), "Kapı 3": ("Port 3", "Port 3"), "Kapı 4": ("Port 4", "Port 4"),
    "Mor / Yeşil": ("Purple / Green", "Violet / Vert"),
    "Tür": ("Type", "Type"),
    "Dijital, çift sinyal": ("Digital, two signals", "Numérique, 2 signaux"),
    "pin2 (D13) dahili LED ile ortak": ("pin2 (D13) is shared with the built-in LED", "pin2 (D13) = LED intégrée"),
    "Takılabilen modüller": ("Modules that fit", "Modules compatibles"),
    "LED, Buzzer, Buton": ("LED, Buzzer, Button", "LED, Buzzer, Bouton"),
    "Hareket (PIR), Eğim": ("Motion (PIR), Tilt", "Mouvement (PIR), Inclinaison"),
    "RGB LED, Sıcaklık-Nem": ("RGB LED, Temperature-Humidity", "LED RVB, Température-Humidité"),
    "Ultrasonik mesafe": ("Ultrasonic distance", "Distance à ultrasons"),
    "Dijital + PWM, çift sinyal": ("Digital + PWM, two signals", "Numérique + PWM, 2 signaux"),
    "D10 ve D11 PWM destekler": ("D10 and D11 support PWM", "D10 et D11 gèrent le PWM"),
    "Kırmızı / Sarı": ("Red / Yellow", "Rouge / Jaune"),
    "Yalnız analog giriş": ("Analog input only", "Entrée analogique seulement"),
    "A6 ve A7 dijital çıkış veremez": ("A6 and A7 cannot be digital outputs", "A6 et A7 ne peuvent pas être des sorties numériques"),
    "Işık (LDR), Potansiyometre": ("Light (LDR), Potentiometer", "Lumière (LDR), Potentiomètre"),
    "Toprak nem, Su seviye": ("Soil moisture, Water level", "Humidité du sol, Niveau d'eau"),
    "Joystick (X = pin4, Y = pin2)": ("Joystick (X = pin4, Y = pin2)", "Joystick (X = pin4, Y = pin2)"),
    "Çizgi izleme (sol = pin4, sağ = pin2)": ("Line tracking (left = pin4, right = pin2)", "Suivi de ligne (gauche = pin4, droite = pin2)"),
    "Kırmızı / Beyaz": ("Red / White", "Rouge / Blanc"),
    "I2C + analog giriş": ("I2C + analog input", "I2C + entrée analogique"),
    "I2C hattı PCA9685 ile ortak": ("I2C bus shared with the PCA9685", "Bus I2C partagé avec le PCA9685"),
    "LCD ekran (yalnız bu kapı)": ("LCD screen (this port only)", "Écran LCD (ce port seulement)"),
    "Joystick, Çizgi izleme": ("Joystick, Line tracking", "Joystick, Suivi de ligne"),
    "Dahili bileşenler": ("Built-in parts", "Composants intégrés"),
    "Kullanıcı LED": ("User LED", "LED utilisateur"),
    "Pasif buzzer": ("Passive buzzer", "Buzzer passif"),
    "RGB LED x2 (NeoPixel)": ("RGB LED x2 (NeoPixel)", "LED RVB x2 (NeoPixel)"),
    "ESP-01 soketi": ("ESP-01 socket", "Support ESP-01"),
    "Bluetooth, ESP-01 ve USB aynı seri hattı (D0/D1) paylaşır. ESP-01 takılıyken kod yüklenmez.": ("Bluetooth, the ESP-01 and USB share the same serial line (D0/D1). Code won't upload while the ESP-01 is plugged in.", "Le Bluetooth, l'ESP-01 et l'USB partagent la même liaison série (D0/D1). Le code ne se téléverse pas quand l'ESP-01 est branché."),
    "Serbest jumper pinleri: A0–A3, D2–D7.  Dahili IR alıcı, buton ve LDR bu kartta yoktur.": ("Free jumper pins: A0–A3, D2–D7.  This board has no built-in IR receiver, button or LDR.", "Broches libres : A0–A3, D2–D7.  Cette carte n'a ni récepteur IR, ni bouton, ni LDR intégrés."),
    "Şematik gösterimdir; kartın fiziksel yerleşimini temsil etmez.": ("Schematic view; it does not show the physical layout of the board.", "Vue schématique ; elle ne montre pas la disposition réelle de la carte."),
    "Pinoo Moto kapı ve pin haritası": ("Pinoo Moto port and pin map", "Carte des ports et des broches de Pinoo Moto"),
    "Hangi modül hangi kapıya takılır?": ("Which module goes into which port?", "Quel module va sur quel port ?"),
    "Pinoo Moto, dört RJ11 kapısı: Kapı 1–2 dijital, Kapı 3 analog, Kapı 4 I2C + analog": ("Pinoo Moto, four RJ11 ports: Ports 1–2 digital, Port 3 analog, Port 4 I2C + analog", "Pinoo Moto, quatre ports RJ11 : ports 1–2 numériques, port 3 analogique, port 4 I2C + analogique"),
    "Modül": ("Module", "Module"),
    "Dijital": ("Digital", "Numérique"),
    "Buton": ("Button", "Bouton"),
    "Hareket (PIR)": ("Motion (PIR)", "Mouvement (PIR)"),
    "Eğim ve Darbe": ("Tilt and Shock", "Inclinaison et choc"),
    "RGB LED": ("RGB LED", "LED RVB"),
    "Sıcaklık-Nem (DHT11)": ("Temperature-Humidity (DHT11)", "Température-Humidité (DHT11)"),
    "Çift sinyal": ("Two signals", "Deux signaux"),
    "Çizgi izleme": ("Line tracking", "Suivi de ligne"),
    "İki analog": ("Two analog", "Deux analogiques"),
    "Işık (LDR)": ("Light (LDR)", "Lumière (LDR)"),
    "Analog": ("Analog", "Analogique"),
    "Potansiyometre": ("Potentiometer", "Potentiomètre"),
    "Toprak nem": ("Soil moisture", "Humidité du sol"),
    "Su seviye": ("Water level", "Niveau d'eau"),
    "LCD ekran": ("LCD screen", "Écran LCD"),
    "Kapı 3'ün pinleri (A6, A7) yalnız analog giriştir. Kapı 4 I2C hattıdır ve motor sürücüsüyle (PCA9685) ortaktır.": ("Port 3's pins (A6, A7) are analog inputs only. Port 4 is the I2C bus and is shared with the motor driver (PCA9685).", "Les broches du port 3 (A6, A7) sont seulement des entrées analogiques. Le port 4 est le bus I2C, partagé avec le pilote de moteurs (PCA9685)."),
    "Joystick iki analog pin kullanır (X = pin4, Y = pin2), bu yüzden Kapı 3 veya Kapı 4'e takılır.": ("The joystick uses two analog pins (X = pin4, Y = pin2), so it goes into Port 3 or Port 4.", "Le joystick utilise deux broches analogiques (X = pin4, Y = pin2) : il se branche donc sur le port 3 ou le port 4."),
    "Pinoo Moto modül ve kapı uyumluluğu": ("Pinoo Moto module and port compatibility", "Compatibilité des modules et des ports de Pinoo Moto"),
    "Pinoo Moto: Motor Kanal Haritası": ("Pinoo Moto: Motor Channel Map", "Pinoo Moto : carte des canaux moteur"),
    "DC motor, step motor ve servo kanalları aynı 16 kanallı sürücüden (PCA9685) gelir": ("DC motor, stepper motor and servo channels all come from the same 16-channel driver (PCA9685)", "Les canaux des moteurs DC, pas à pas et servo viennent tous du même pilote à 16 canaux (PCA9685)"),
    "16 kanal, 0x40": ("16 channels, 0x40", "16 canaux, 0x40"),
    "kanalları": ("channels", "canaux"),
    "motor sürücü": ("motor driver", "pilote de moteurs"),
    "çıkışları": ("outputs", "sorties"),
    "Motorlar VM1 / VM2 güç hatlarından beslenir.": ("The motors are powered from the VM1 / VM2 power lines.", "Les moteurs sont alimentés par les lignes VM1 / VM2."),
    "Sürücü 1": ("Driver 1", "Pilote 1"), "Sürücü 2": ("Driver 2", "Pilote 2"), "Sürücü 3": ("Driver 3", "Pilote 3"), "Sürücü 4": ("Driver 4", "Pilote 4"),
    "Kanal 0–3": ("Channels 0–3", "Canaux 0–3"), "Kanal 4–7": ("Channels 4–7", "Canaux 4–7"),
    "Kanal 8–11": ("Channels 8–11", "Canaux 8–11"), "Kanal 12–15": ("Channels 12–15", "Canaux 12–15"),
    "DC motor (iki adet)": ("DC motor (two)", "Moteur DC (deux)"),
    "MOTOR1: kanal 0, 1": ("MOTOR1: channels 0, 1", "MOTOR1 : canaux 0, 1"),
    "MOTOR2: kanal 2, 3": ("MOTOR2: channels 2, 3", "MOTOR2 : canaux 2, 3"),
    "MOTOR3: kanal 4, 5": ("MOTOR3: channels 4, 5", "MOTOR3 : canaux 4, 5"),
    "MOTOR4: kanal 6, 7": ("MOTOR4: channels 6, 7", "MOTOR4 : canaux 6, 7"),
    "MOTOR5: kanal 8, 9": ("MOTOR5: channels 8, 9", "MOTOR5 : canaux 8, 9"),
    "MOTOR6: kanal 10, 11": ("MOTOR6: channels 10, 11", "MOTOR6 : canaux 10, 11"),
    "MOTOR7: kanal 12, 13": ("MOTOR7: channels 12, 13", "MOTOR7 : canaux 12, 13"),
    "MOTOR8: kanal 14, 15": ("MOTOR8: channels 14, 15", "MOTOR8 : canaux 14, 15"),
    "veya": ("or", "ou"),
    "Step motor (bir adet)": ("Stepper motor (one)", "Moteur pas à pas (un)"),
    "Kanal 0, 1, 2, 3": ("Channels 0, 1, 2, 3", "Canaux 0, 1, 2, 3"),
    "Kanal 4, 5, 6, 7": ("Channels 4, 5, 6, 7", "Canaux 4, 5, 6, 7"),
    "Kanal 8, 9, 10, 11": ("Channels 8, 9, 10, 11", "Canaux 8, 9, 10, 11"),
    "Kanal 12, 13, 14, 15": ("Channels 12, 13, 14, 15", "Canaux 12, 13, 14, 15"),
    "Servo (dört adede kadar)": ("Servo (up to four)", "Servo (jusqu'à quatre)"),
    "Önemli kural": ("Important rule", "Règle importante"),
    "Bir sürücü bloğu aynı anda yalnızca tek türde kullanılır: iki DC motor, ya da bir step motor, ya da servo kanalları.": ("A driver block can only be used for one kind at a time: two DC motors, or one stepper motor, or servo channels.", "Un bloc pilote ne sert qu'à un seul type à la fois : deux moteurs DC, ou un moteur pas à pas, ou des canaux servo."),
    "Örnek: STEPPER1 kullanıyorsan MOTOR1 ve MOTOR2 aynı kanalları kullandığı için birlikte çalıştırılamaz.": ("Example: if you use STEPPER1, MOTOR1 and MOTOR2 can't run at the same time, because they use the same channels.", "Exemple : si tu utilises STEPPER1, MOTOR1 et MOTOR2 ne peuvent pas fonctionner en même temps, car ils utilisent les mêmes canaux."),
    "DC: IN1 yön, IN2 hız (0–255). setSpeed negatifse motor geri döner.": ("DC: IN1 direction, IN2 speed (0–255). A negative setSpeed turns the motor backward.", "DC : IN1 sens, IN2 vitesse (0–255). Avec un setSpeed négatif, le moteur tourne en arrière."),
    "Pinoo Moto motor kanal haritası": ("Pinoo Moto motor channel map", "Carte des canaux moteur de Pinoo Moto"),
}

TR_HARF = re.compile(r"[çğıöşüÇĞİÖŞÜ]")

for goreli in SVGLER:
    kaynak = (KOK / "docs" / "tr" / goreli).read_text(encoding="utf-8")
    for sira, dil in enumerate(["en", "fr"]):
        s = kaynak

        def metin(m):
            ham = m.group(1)
            ic = ham.strip()
            ceviri = C.get(html.unescape(ic))
            if not ceviri:
                return m.group(0)
            return ">" + ham.replace(ic, html.escape(ceviri[sira], quote=False)) + "<"

        s = re.sub(r">([^<>]+)<", metin, s)
        s = re.sub(r'aria-label="([^"]+)"',
                   lambda m: 'aria-label="' + html.escape(C.get(m.group(1), (m.group(1), m.group(1)))[sira]) + '"', s)
        kalan = [x.strip() for x in re.findall(r">([^<>]+)<", s) if TR_HARF.search(x)]
        hedef = KOK / "docs" / dil / goreli
        hedef.parent.mkdir(parents=True, exist_ok=True)
        hedef.write_text(s, encoding="utf-8", newline="\n")
        print(dil, goreli, "| Türkçe kalan:", kalan[:3] if kalan else "yok")
